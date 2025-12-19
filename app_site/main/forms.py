from django import forms
from .models import Reviews, Customer
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class ImageForm(forms.Form):
    image = forms.ImageField()

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Reviews
        fields = ('username', 'review')


# вроде норм
class SignUp(UserCreationForm):
    email = forms.EmailField(max_length=50, help_text='Введите свой email')
    phone_number = forms.CharField(max_length=50, help_text='Введите свой email',
                                   widget=forms.TextInput(attrs={
            'placeholder': '+7 (___) ___ __-__',
            'pattern': '\+7\s\(\d{3}\)\s\d{3}\s\d{2}-\d{2}',
            'inputmode': 'numeric',
            'id': 'phone-input',  
        }),)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Делаем пароли видимыми по умолчанию и разрешаем копирование
        self.fields['password1'].widget = forms.TextInput(attrs={
            'autocomplete': 'new-password',
            'class': 'password-toggle',
        })
        self.fields['password2'].widget = forms.TextInput(attrs={
            'autocomplete': 'new-password',
            'class': 'password-toggle',
        })

    
    class Meta:
        model = Customer
        fields = ('username', 'phone_number', 'email', 'password1', 'password2')

# class LoginForm(AuthenticationForm):
#     email = forms.EmailField(max_length=50, help_text='Введите свой email')

#     class Meta:
#         model = Customer
#         fields = ('user', 'username', 'phone_number', 'email')
