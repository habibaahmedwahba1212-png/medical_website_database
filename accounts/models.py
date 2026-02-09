from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

# =========================
# Department Choices
# =========================
DEPARTMENT_CHOICES = (
    ('DERMATOLOGY', 'Dermatology'),
    ('NEUROLOGY', 'Neurology'),
    ('GENERAL', 'General Medicine'),
    ('CARDIOLOGY', 'Cardiology'),
    ('ORTHOPEDICS', 'Orthopedics'),
)
# =========================
# Role
# =========================
class Role(models.Model):
    role_name = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.role_name

# =========================
# User Manager
# =========================
class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.is_active = True
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra_fields)


# =========================
# User
# =========================
class User(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to="profiles/", blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email
# =========================
# Authentication Token
# =========================
class AuthenticationToken(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="auth_tokens"
    )
    token = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()


# =========================
# Patient
# =========================
class Patient(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="patient_profile"
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10)

    email = models.EmailField()
    phone = models.CharField(max_length=20)

    personal_image = models.ImageField(
        upload_to="patients/",
        blank=True,
        null=True
    )

    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# =========================
# Patient Contact
# =========================
class PatientContact(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="contacts"
    )
    contact_name = models.CharField(max_length=100)
    relationship = models.CharField(max_length=50)
    contact_phone = models.CharField(max_length=20)


# =========================
# Patient Medical Info
# =========================
class PatientMedicalInfo(models.Model):

    BLOOD_TYPE_CHOICES = (
        ("A+", "A+"), ("A-", "A-"),
        ("B+", "B+"), ("B-", "B-"),
        ("AB+", "AB+"), ("AB-", "AB-"),
        ("O+", "O+"), ("O-", "O-"),
    )

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="medical_info"
    )

    weight = models.FloatField()
    height = models.FloatField()
    pressure = models.CharField(max_length=20, blank=True)

    blood_type = models.CharField(
        max_length=3,
        choices=BLOOD_TYPE_CHOICES,
        blank=True
    )

    allergies = models.TextField(blank=True)
    chronic_diseases = models.TextField(blank=True)
    medical_history = models.TextField(blank=True)


# =========================
# Hospital
# =========================
class Hospital(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES, default='GENERAL')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
# =========================
# Doctor
# =========================
class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="doctor_profile")
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name="doctors")
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    personal_image = models.ImageField(upload_to="doctors/", blank=True, null=True)
    years_of_experience = models.PositiveIntegerField()
    license_number = models.CharField(max_length=100)

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"
# =========================
# Doctor Schedule
# =========================
class DoctorSchedule(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    working_day = models.CharField(max_length=20)
    start_time = models.TimeField()
    end_time = models.TimeField()


# =========================
# Doctor Certification
# =========================
class DoctorCertification(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    certification_name = models.CharField(max_length=200)
    issued_by = models.CharField(max_length=200)
    issue_date = models.DateField()


# =========================
# Appointment
# =========================
class Appointment(models.Model):

    STATUS_CHOICES = (
        ("BOOKED", "Booked"),
        ("COMPLETED", "Completed"),
        ("CANCELLED", "Cancelled"),
    )

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)

    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)


# =========================
# Doctor Availability
# =========================
class DoctorAvailability(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    available_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()


# =========================
# Medical Record
# =========================
class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)

    diagnosis = models.TextField()
    doctor_notes = models.TextField(blank=True)
    treatment_plan = models.TextField(blank=True)


# =========================
# Medical Image
# =========================
class MedicalImage(models.Model):

    IMAGE_TYPE_CHOICES = (
        ("MRI", "MRI"),
        ("SKIN", "Skin Image"),
    )

    medical_record = models.ForeignKey(
        MedicalRecord,
        on_delete=models.CASCADE,
        related_name="medical_images"
    )

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    image_type = models.CharField(max_length=10, choices=IMAGE_TYPE_CHOICES)
    image_file = models.ImageField(upload_to="medical_images/")
    upload_date = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True)


# =========================
# AI Analysis
# =========================
class AIAnalysis(models.Model):

    DISEASE_TYPE_CHOICES = (
        ("TUMOR", "Tumor"),
        ("SKIN", "Skin Disease"),
    )

    medical_image = models.OneToOneField(
        MedicalImage,
        on_delete=models.CASCADE,
        related_name="analysis"
    )

    model_name = models.CharField(max_length=100)
    disease_type = models.CharField(max_length=20, choices=DISEASE_TYPE_CHOICES)
    disease_name = models.CharField(max_length=100)
    prediction_result = models.TextField()
    confidence_score = models.FloatField()
    analysis_date = models.DateTimeField(auto_now_add=True)


# =========================
# Notification
# =========================
class Notification(models.Model):

    NOTIFICATION_TYPE_CHOICES = (
        ("APPOINTMENT", "Appointment"),
        ("AI_RESULT", "AI Result"),
    )

    STATUS_CHOICES = (
        ("READ", "Read"),
        ("UNREAD", "Unread"),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPE_CHOICES)
    message_content = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="UNREAD")
    created_at = models.DateTimeField(auto_now_add=True)


# =========================
# Language
# =========================
class Language(models.Model):
    language_code = models.CharField(max_length=5, unique=True)


# =========================
# Translation
# =========================
class Translation(models.Model):
    table_name = models.CharField(max_length=100)
    column_name = models.CharField(max_length=100)
    language = models.ForeignKey(Language, on_delete=models.CASCADE)
    translated_text = models.TextField()
