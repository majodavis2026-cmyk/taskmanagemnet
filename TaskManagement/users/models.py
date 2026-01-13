from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Role(models.Model):
    """
    Defines the role of a user in the system.
    """

    SUPERADMIN = 'SUPERADMIN'
    ADMIN = 'ADMIN'
    USER = 'USER'

    ROLE_CHOICES = [
        (SUPERADMIN, 'Super Admin'),
        (ADMIN, 'Admin'),
        (USER, 'User'),
    ]

    name = models.CharField(max_length=20, choices=ROLE_CHOICES, unique=True)

    def __str__(self):
        return self.name


class UserProfile(models.Model):
    """
    Extends Django's default User model to attach a role and admin assignment.
    """

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'  # ✅ now you can use request.user.profile
    )

    role = models.ForeignKey(
        Role,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    admin = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='assigned_users'  # users assigned to this admin
    )

    def __str__(self):
        return f"{self.user.username} - {self.role}"


# --------------------------
# SIGNAL: auto-create profile
# --------------------------
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)



# from django.db import models
#
# # Create your models here.
# from django.db import models
# from django.contrib.auth.models import User
#
# class Role(models.Model):
#     """
#     Defines the role of a user in the system.
#     """
#
#     SUPERADMIN = 'SUPERADMIN'
#     ADMIN = 'ADMIN'
#     USER = 'USER'
#
#     ROLE_CHOICES = [
#         (SUPERADMIN, 'Super Admin'),
#         (ADMIN, 'Admin'),
#         (USER, 'User'),
#     ]
#
#     name = models.CharField(
#         max_length=20,
#         choices=ROLE_CHOICES,
#         unique=True
#     )
#
#     def __str__(self):
#         return self.name
#
#
# class UserProfile(models.Model):
#     """
#     Extends Django's default User model
#     to attach a role.
#     """
#
#     user = models.OneToOneField(
#         User,
#         on_delete=models.CASCADE,
#         related_name='profile'
#     )
#
#     role = models.ForeignKey(
#         Role,
#         on_delete=models.SET_NULL,
#         null=True,
#         blank=True
#     )
#
#
#
#
#     def __str__(self):
#         return f"{self.user.username} - {self.role}"
#
#     from django.db.models.signals import post_save
#     from django.dispatch import receiver
#
#     @receiver(post_save, sender=User)
#     def create_user_profile(sender, instance, created, **kwargs):
#         if created:
#             UserProfile.objects.create(user=instance)
#
#
#
# class UserProfile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     role = models.ForeignKey(Role, on_delete=models.CASCADE)
#     admin = models.ForeignKey(
#         User,
#         null=True,
#         blank=True,
#         on_delete=models.SET_NULL,
#         related_name='assigned_users'
#     )
