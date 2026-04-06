from django.db import models
from django.utils import timezone

# Create your models here.

# INSERT INTO posts_post () ==> Post.objects.create(header="dasda", description="tesdad", user=1, rate=1)

# SELECT * FROM posts_post; ==> posts = Post.objects.all()

# SELECT * FROM posts_post WHERE user = 1; ==> posts = Post.objects.filter(user=1)

# UPDATE FROM posts_post SET user = 2 WHERE user = 1; post = posts[1]
# post.user = 2


# SELECT * FROM posts_post WHERE id = 1; post = Posts.objects.get(id=1)


# SELECT * FROM posts_post WHERE header ILIKE '% AB %'; posts = Post.objects.filter(header__icontains="ab", is_deleted = False)


class User(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True, null=True) # added email
    created_at = models.DateTimeField(auto_created=True) # REgistration date
    surname = models.CharField(max_length=255)
    age = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Tags(models.Model):
    title = models.CharField(max_length=255)


class Post(models.Model):
    # Renamed from header/description to match specs
    title = models.CharField(max_length=255)
    content = models.TextField()
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(default=timezone.now)
    # This links the Post to Author (User)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")

    def __str__(self):
        return self.title



    # New fields requested
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(default=timezone.now) 

    # Keeping existing ones because they are useful
    tags = models.ManyToManyField('Tags', blank=True)
    user = models.ForeignKey('User', on_delete=models.CASCADE, null=True, blank=True)
    image = models.ImageField(upload_to="posts", null=True, blank=True)

    def __str__(self):
        return self.title # Updated to match renamed field