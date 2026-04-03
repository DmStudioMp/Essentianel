## USERS APP

### IMPLEMENTATION

#### FIRST

install the necessary packages for the implementation of this module.

- Django Rest Framework
  pip install djangorestframework
  pip install markdown # Markdown support for the browsable API.
  pip install django-filter
- Django Authtoken
  pip install django-rest-authtoken

#### SECOND

includes the necessary permissions for user authentication in the settings file

```
REST_FRAMEWORK = {
'DEFAULT_AUTHENTICATION_CLASSES': (
'rest_framework.authentication.TokenAuthentication',
'rest_framework.authentication.SessionAuthentication',
),
}
```
