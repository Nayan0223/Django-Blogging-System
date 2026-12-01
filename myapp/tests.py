from django.contrib import admin
from django.contrib.auth.models import User
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from taggit.models import Tag

from .forms import AdminUserCreationForm
from .models import Category, Comment, Post, Subscriber, UserProfile


@override_settings(
    ALLOWED_HOSTS=['*'],
    EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
)
class BloggingSystemTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='author1',
            email='author1@example.com',
            password='password123',
        )
        self.superuser = User.objects.create_superuser(
            username='admin1',
            email='admin1@example.com',
            password='password123',
        )
        self.category = Category.objects.create(
            name='Technology',
            slug='technology',
        )
        self.post = Post.objects.create(
            author=self.user,
            title='First Tech Post',
            content='<p>Hello Django</p>',
            category=self.category,
            is_published=True,
        )

    def test_user_profile_created_via_signal(self):
        self.assertTrue(UserProfile.objects.filter(user=self.user).exists())
        self.assertEqual(self.user.profile.profile_image.name, 'profile_pics/default.jpg')

    def test_public_pages_return_200(self):
        urls = [
            reverse('home'),
            reverse('all_posts'),
            reverse('about'),
            reverse('technology'),
            reverse('lifestyle'),
            reverse('image_gallery'),
            reverse('search_posts') + '?q=Tech',
            reverse('post_detail', args=[self.post.pk]),
            reverse('category_posts', args=[self.category.slug]),
            reverse('user_public_profile', args=[self.user.username]),
        ]
        for url in urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, f'Failed for {url}')

    def test_create_post_saves_tags(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse('create_post'),
            {
                'title': 'Tagged Post',
                'content': '<p>Body with tags</p>',
                'category': self.category.pk,
                'tags': 'django, python',
                'is_published': True,
            },
        )
        self.assertEqual(response.status_code, 302)
        created = Post.objects.get(title='Tagged Post')
        tag_names = set(created.tags.names())
        self.assertEqual(tag_names, {'django', 'python'})

    def test_post_detail_comments_and_invalid_parent_id(self):
        parent = Comment.objects.create(
            post=self.post,
            author=self.user,
            content='Top comment',
        )
        other_post = Post.objects.create(
            author=self.user,
            title='Second Post',
            content='<p>Second</p>',
            is_published=True,
        )
        other_comment = Comment.objects.create(
            post=other_post,
            author=self.user,
            content='Other post comment',
        )

        # Authenticated valid reply
        self.client.force_login(self.user)
        resp = self.client.post(
            reverse('post_detail', args=[self.post.pk]),
            {'content': 'Valid reply', 'parent_id': str(parent.pk)},
        )
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(Comment.objects.get(content='Valid reply').parent, parent)

        # Authenticated nonexistent and non-numeric parent_id should not crash
        for bad_parent in ['999999', 'abc', str(other_comment.pk)]:
            resp = self.client.post(
                reverse('post_detail', args=[self.post.pk]),
                {'content': f'Safe {bad_parent}', 'parent_id': bad_parent},
            )
            self.assertEqual(resp.status_code, 302)
            self.assertIsNone(Comment.objects.get(content=f'Safe {bad_parent}').parent)

        # Guest comment
        self.client.logout()
        resp = self.client.post(
            reverse('post_detail', args=[self.post.pk]),
            {
                'guest_name': 'Guest User',
                'guest_email': 'guest@example.com',
                'content': 'Guest hello',
            },
        )
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(Comment.objects.filter(content='Guest hello', author__isnull=True).exists())

    def test_admin_permissions_and_views(self):
        # Unauthenticated users redirected to login
        resp = self.client.get(reverse('admin_post_list'))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/login/', resp.url)

        resp = self.client.get(reverse('admin_delete_category', args=[self.category.pk]))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/login/', resp.url)

        # Non-superuser redirected away from admin_post_list
        self.client.force_login(self.user)
        resp = self.client.get(reverse('admin_post_list'))
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp.url, reverse('home'))

        # Superuser can access admin pages cleanly
        Tag.objects.create(name='News', slug='news')
        self.client.force_login(self.superuser)
        for name in ('admin_post_list', 'admin_categories', 'admin_tags', 'admin_content'):
            resp = self.client.get(reverse(name))
            self.assertEqual(resp.status_code, 200, f'Failed for {name}')

    def test_newsletter_sent_once_on_publish(self):
        Subscriber.objects.create(email='sub@example.com')
        draft = Post.objects.create(
            author=self.user,
            title='Newsletter Post',
            content='<p>News</p>',
            is_published=False,
        )
        self.assertEqual(len(mail.outbox), 0)

        draft.is_published = True
        draft.save()
        self.assertEqual(len(mail.outbox), 1)
        draft.refresh_from_db()
        self.assertTrue(draft.newsletter_sent)

        # Saving again should not re-send
        draft.title = 'Newsletter Post Updated'
        draft.save()
        self.assertEqual(len(mail.outbox), 1)

    def test_admin_user_creation_form_and_admin_registrations(self):
        form = AdminUserCreationForm(
            data={
                'username': 'newmember',
                'email': 'newmember@example.com',
                'first_name': 'New',
                'last_name': 'Member',
                'is_active': True,
                'is_staff': False,
                'is_superuser': False,
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            }
        )
        self.assertTrue(form.is_valid(), form.errors)
        created_user = form.save()
        self.assertEqual(created_user.email, 'newmember@example.com')

        self.assertIn(Category, admin.site._registry)
        self.assertIn(UserProfile, admin.site._registry)
