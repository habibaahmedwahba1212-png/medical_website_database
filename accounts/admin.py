from django.contrib import admin
from .models import (
    Role,
    User,
    AuthenticationToken,
    Patient,
    PatientContact,
    PatientMedicalInfo,
    Hospital,
    Doctor,
    DoctorSchedule,
    DoctorCertification,
    Appointment,
    DoctorAvailability,
    MedicalRecord,
    MedicalImage,
    AIAnalysis,
    Notification,
    Language,
    Translation
)

# =========================
# Role
# =========================
@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('id', 'role_name')


# =========================
# User
# =========================
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'role', 'is_active')
    list_filter = ('role', 'is_active')
    search_fields = ('email',)


# =========================
# Authentication Token
# =========================
@admin.register(AuthenticationToken)
class AuthenticationTokenAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at', 'expires_at')


# =========================
# Patient
# =========================
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email')
    search_fields = ('first_name', 'last_name', 'email')


# =========================
# Patient Contact
# =========================
@admin.register(PatientContact)
class PatientContactAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'contact_name', 'contact_phone')


# =========================
# Patient Medical Info
# =========================
@admin.register(PatientMedicalInfo)
class PatientMedicalInfoAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'weight', 'height', 'blood_type', 'pressure')


# =========================
# Hospital 
# =========================
@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'department',
        'phone',
        'email',
        'created_at'
    )


# =========================
# Doctor
# =========================
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'specialization', 'hospital')
    list_filter = ('hospital', 'specialization')
    search_fields = ('first_name', 'last_name')


# =========================
# Doctor Schedule
# =========================
@admin.register(DoctorSchedule)
class DoctorScheduleAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctor', 'working_day', 'start_time', 'end_time')


# =========================
# Doctor Certification
# =========================
@admin.register(DoctorCertification)
class DoctorCertificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctor', 'certification_name', 'issued_by')


# =========================
# Appointment
# =========================
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'appointment_date', 'status')
    list_filter = ('status', 'appointment_date')


# =========================
# Doctor Availability
# =========================
@admin.register(DoctorAvailability)
class DoctorAvailabilityAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctor', 'available_date', 'start_time', 'end_time')


# =========================
# Medical Record
# =========================
@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'appointment')


# =========================
# Medical Image
# =========================
@admin.register(MedicalImage)
class MedicalImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'image_type', 'upload_date')
    list_filter = ('image_type',)


# =========================
# AI Analysis
# =========================
@admin.register(AIAnalysis)
class AIAnalysisAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'medical_image',
        'disease_type',
        'disease_name',
        'confidence_score',
        'analysis_date'
    )
    list_filter = ('disease_type',)


# =========================
# Notification
# =========================
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'notification_type',
        'status',
        'created_at'
    )
    list_filter = ('notification_type', 'status')


# =========================
# Language
# =========================
@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ('id', 'language_code')


# =========================
# Translation
# =========================
@admin.register(Translation)
class TranslationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'table_name',
        'column_name',
        'language',
        'translated_text'
    )
    list_filter = ('language', 'table_name')
