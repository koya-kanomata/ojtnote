from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager


class Buka(models.Model):
    buka_code = models.CharField(max_length=10, primary_key=True)
    buka_name = models.CharField(max_length=50)

    def __str__(self):
        return self.buka_name


class ShainUserManager(BaseUserManager):
    def create_user(self, shain_id, shain_name, shain_type, buka=None, password=None, **extra_fields):
        if not shain_id:
            raise ValueError("社員ID (shain_id) は必須です")
        user = self.model(
            shain_id=shain_id,
            shain_name=shain_name,
            shain_type=shain_type,
            buka=buka,
            **extra_fields
        )
        # パスワード不要ならここはスキップしてもOK（今回は未使用）
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, shain_id, shain_name="管理者", shain_type="GC", password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(shain_id, shain_name, shain_type, password=password, **extra_fields)


class Shain(AbstractBaseUser, PermissionsMixin):
    SHAIN_TYPE_CHOICES = [
        ("1年目", "1年目"),
        ("2年目", "2年目"),
        ("トレーナー", "トレーナー"),
        ("GC", "上司"),
    ]

    shain_id = models.CharField(max_length=10, unique=True)  # ← これでid不要
    shain_name = models.CharField(max_length=50)
    shain_type = models.CharField(max_length=20, choices=SHAIN_TYPE_CHOICES)
    buka = models.ForeignKey("Buka", on_delete=models.CASCADE, null=True, blank=True)
    nyusha_nendo = models.IntegerField(default=2025)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = "shain_id"
    REQUIRED_FIELDS = ["shain_name", "shain_type"]

    objects = ShainUserManager()

    def __str__(self):
        return f"{self.shain_name} ({self.shain_id})"


class ShidoKankei(models.Model):
    trainee = models.ForeignKey(Shain, to_field="shain_id", on_delete=models.CASCADE, related_name="trainee_rel")
    trainer = models.ForeignKey(Shain, to_field="shain_id", on_delete=models.CASCADE, related_name="trainer_rel")


class Comment(models.Model):
    comment_id = models.AutoField(primary_key=True)
    nendo = models.IntegerField()   # 年度
    month = models.IntegerField()   # 月
    category = models.CharField(max_length=50)
    trainee_comment = models.TextField(blank=True, null=True)
    trainer_comment = models.TextField(blank=True, null=True)
    touroku_datetime = models.DateTimeField(auto_now_add=True)
    trainee = models.ForeignKey(Shain, to_field="shain_id", on_delete=models.CASCADE, related_name="comments_as_trainee")
    trainer = models.ForeignKey(Shain, to_field="shain_id", on_delete=models.CASCADE, related_name="comments_as_trainer")

