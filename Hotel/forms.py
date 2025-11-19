from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from .models import Cliente, Habitacion, validar_cedula


# --- LOGIN ---
class CustomLoginForm(AuthenticationForm):
    error_messages = {
        'invalid_login': "Usuario o contraseña incorrectos.",
        'inactive': "Esta cuenta está inactiva.",
    }

    def clean(self):
        username = self.cleaned_data.get('username')
        if username and not User.objects.filter(username=username).exists():
            raise forms.ValidationError("Usuario no registrado.", code='invalid_login')
        return super().clean()


# --- REGISTRO ---
class RegistroClienteForm(forms.ModelForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    first_name = forms.CharField(label="Nombre", widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(label="Apellido", widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    confirm_password = forms.CharField(label="Confirmar Pass",widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    cedula = forms.CharField(validators=[validar_cedula], widget=forms.TextInput(attrs={'class': 'form-control'}))
    telefono = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))
    fecha_nacimiento = forms.DateField(label="Fecha Nacimiento",widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))
    direccion = forms.CharField(widget=forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password']
        widgets = {'username': forms.TextInput(attrs={'class': 'form-control'})}

    def clean_email(self):
        if User.objects.filter(email=self.cleaned_data['email']).exists():
            raise forms.ValidationError("Email ya registrado.")
        return self.cleaned_data['email']

    def clean_cedula(self):
        if Cliente.objects.filter(cedula=self.cleaned_data['cedula']).exists():
            raise forms.ValidationError("Cédula ya registrada.")
        return self.cleaned_data['cedula']

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password") != cleaned_data.get("confirm_password"):
            self.add_error('confirm_password', "Las contraseñas no coinciden.")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
            Cliente.objects.create(
                user=user,
                cedula=self.cleaned_data["cedula"],
                telefono=self.cleaned_data["telefono"],
                fecha_nacimiento=self.cleaned_data["fecha_nacimiento"],
                direccion=self.cleaned_data["direccion"]
            )
        return user


# --- HABITACIÓN ---
class HabitacionForm(forms.ModelForm):
    class Meta:
        model = Habitacion
        fields = '__all__'
        widgets = {
            'numero': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'disponible': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }