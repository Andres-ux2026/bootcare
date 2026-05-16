# BootcampConnect

Red social privada para bootcamps tecnológicos. MVP desarrollado con Django 6.0 + TailwindCSS.

---

## 1. Settings (`core/settings.py`)

### Configuración General

| Variable | Valor | Propósito |
|---|---|---|
| `SECRET_KEY` | `"django-insecure-..."` | Clave criptográfica para firmar sesiones, tokens CSRF y cookies. En producción debe cambiarse por una variable de entorno. |
| `DEBUG` | `True` | Modo desarrollo. Muestra trazas de error detalladas. En producción debe ser `False`. |
| `ALLOWED_HOSTS` | `["*"]` | Hosts permitidos para servir la app. `"*"` permite cualquier host en desarrollo. En producción se restringe al dominio real. |
| `ROOT_URLCONF` | `"core.urls"` | Archivo raíz donde Django busca los patrones de URL. |
| `WSGI_APPLICATION` | `"core.wsgi.application"` | Punto de entrada WSGI para servidores de producción (Gunicorn, uWSGI). |
| `LANGUAGE_CODE` | `"es"` | Idioma español para etiquetas de formularios, validaciones y traducciones de Django. |
| `TIME_ZONE` | `"America/Santiago"` | Huso horario usado en timestamps (chileno). |
| `USE_I18N` | `True` | Activa el sistema de internacionalización (traducciones). |
| `USE_TZ` | `True` | Almacena fechas en UTC en DB pero las muestra en `TIME_ZONE`. |

### Aplicaciones Instaladas

```python
INSTALLED_APPS = [
    "django.contrib.admin",       # Panel admin /admin/
    "django.contrib.auth",         # Sistema de usuarios, grupos, permisos
    "django.contrib.contenttypes", # Framework de tipos de contenido (permisos genéricos)
    "django.contrib.sessions",     # Soporte de sesiones por cookie
    "django.contrib.messages",     # Sistema de mensajes flash (success/error)
    "django.contrib.staticfiles",  # Servir archivos estáticos (CSS, JS)
    "accounts",   # App: usuarios, perfiles, seguidores
    "posts",      # App: feed, publicaciones, likes
    "comments",   # App: comentarios en publicaciones
    "confessions", # App: sección anónima "Lo que callamos en el Bootcamp"
    "chat",       # App: chat privado 1 a 1
]
```

### Middleware

| Middleware | Función |
|---|---|
| `SecurityMiddleware` | HTTPS redirect, HSTS, seguridad de headers |
| `SessionMiddleware` | Maneja sesiones por cookie |
| `CommonMiddleware` | WWW redirect, URL canonical, prevención de URL con slashes |
| `CsrfViewMiddleware` | Protección CSRF en formularios POST |
| `AuthenticationMiddleware` | Asocia usuario autenticado a `request.user` |
| `MessageMiddleware` | Sistema de mensajes flash |
| `XFrameOptionsMiddleware` | Previene clickjacking con header `X-Frame-Options: DENY` |

### Templates

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # Busca plantillas globales aquí
        "APP_DIRS": True,                   # También busca en templates/ de cada app
    }
]
```

`DIRS` apunta a `bootcampconnect/templates/` para plantillas globales (base.html, login.html). `APP_DIRS: True` permite que cada app tenga su propia carpeta `templates/` sobreescribiendo namespacing.

### Auth (Autenticación)

```python
AUTH_USER_MODEL = "accounts.User"   # Modelo de usuario personalizado (reemplaza auth.User)
LOGIN_URL = "login"                  # URL a la que redirige @login_required si no hay sesión
LOGIN_REDIRECT_URL = "feed"          # URL después de login exitoso
LOGOUT_REDIRECT_URL = "login"        # URL después de logout
```

### Static & Media

```python
STATIC_URL = "static/"               # URL base para archivos estáticos
STATICFILES_DIRS = [BASE_DIR / "static"]  # Carpeta de estáticos en desarrollo
MEDIA_URL = "/media/"                # URL base para archivos subidos
MEDIA_ROOT = BASE_DIR / "media"      # Carpeta donde se almacenan avatares, imágenes de posts
```

---

## 2. URLs — Mapa de Rutas

### `core/urls.py` — Rutas Principales

| Ruta | Include | Propósito |
|---|---|---|
| `admin/` | `admin.site.urls` | Panel administrativo de Django |
| `""` (raíz) | `posts.urls` | El feed principal es la landing page |
| `accounts/` | `accounts.urls` | Registro, perfiles, seguidores |
| `accounts/` | `django.contrib.auth.urls` | login, logout, password reset (built-in) |
| `comments/` | `comments.urls` | CRUD de comentarios |
| `confessions/` | `confessions.urls` | Sección anónima |
| `chat/` | `chat.urls` | Chat privado |

En DEBUG, se agregan rutas estáticas para servir archivos de `MEDIA_ROOT` en `MEDIA_URL`.

### `accounts/urls.py` — Usuarios y Perfiles

| Ruta | View | Name | Propósito |
|---|---|---|---|
| `register/` | `register` | `register` | Formulario de creación de cuenta |
| `perfil/<username>/` | `profile` | `profile` | Vista de perfil público de un usuario |
| `perfil/<username>/seguidores/` | `followers_list` | `followers` | Lista de seguidores |
| `perfil/<username>/seguidos/` | `following_list` | `following` | Lista de usuarios seguidos |
| `perfil/<username>/seguir/` | `follow` | `follow` | Seguir/dejar de seguir (toggle) |
| `editar-perfil/` | `edit_profile` | `edit_profile` | Editar avatar, bio, GitHub, LinkedIn |

### `posts/urls.py` — Publicaciones

| Ruta | View | Name | Propósito |
|---|---|---|---|
| `""` (raíz) | `feed` | `feed` | Feed principal + formulario de nueva publicación |
| `like/<post_id>/` | `like_post` | `like_post` | Dar/quitar like a publicación |
| `eliminar/<post_id>/` | `delete_post` | `delete_post` | Eliminar publicación propia |

### `comments/urls.py` — Comentarios

| Ruta | View | Name | Propósito |
|---|---|---|---|
| `agregar/<post_id>/` | `add_comment` | `add_comment` | Agregar comentario a publicación |
| `eliminar/<comment_id>/` | `delete_comment` | `delete_comment` | Eliminar comentario propio |

### `confessions/urls.py` — Sección Anónima

| Ruta | View | Name | Propósito |
|---|---|---|---|
| `""` (raíz) | `confessions_list` | `confessions` | Lista de confesiones anónimas + formulario |
| `crear/` | `create_confession` | `create_confession` | Crear confesión (POST) |
| `like/<confession_id>/` | `like_confession` | `like_confession` | Dar/quitar like anónimo |
| `comentar/<confession_id>/` | `add_comment` | `confession_comment` | Comentar anónimamente |

### `chat/urls.py` — Chat Privado

| Ruta | View | Name | Propósito |
|---|---|---|---|
| `""` (raíz) | `chat_list` | `chat_list` | Lista de conversaciones activas |
| `<username>/` | `conversation` | `conversation` | Conversación con un usuario |

### Django Auth URLs (`django.contrib.auth.urls`)

Estas vienen incluidas al hacer `include("django.contrib.auth.urls")`:

| Ruta | Name | Propósito |
|---|---|---|
| `login/` | `login` | Formulario de inicio de sesión |
| `logout/` | `logout` | Cerrar sesión (POST) |
| `password_change/` | `password_change` | Cambiar contraseña |
| `password_change/done/` | `password_change_done` | Confirmación de cambio |
| `password_reset/` | `password_reset` | Solicitar restablecimiento |
| `password_reset/done/` | `password_reset_done` | Email enviado |
| `reset/<uidb64>/<token>/` | `password_reset_confirm` | Formulario de nueva contraseña |
| `reset/done/` | `password_reset_complete` | Contraseña restablecida |

---

## 3. Models — Modelos de Datos

### `accounts.User` — Usuario Personalizado

```python
class User(AbstractUser):
```

Hereda de `AbstractUser` (username, password, email, first_name, last_name, is_staff, is_superuser, date_joined, last_login, groups, user_permissions).

**Campos extra:**

| Campo | Tipo | Propósito |
|---|---|---|
| `avatar` | `ImageField(upload_to='avatars/')` | Foto de perfil. `blank=True, null=True` para permitir usuarios sin avatar. Se almacena en `media/avatars/`. |
| `bio` | `TextField(max_length=500)` | Biografía corta (máx 500 caracteres). |
| `github_url` | `URLField` | Enlace a perfil de GitHub. |
| `linkedin_url` | `URLField` | Enlace a perfil de LinkedIn. |
| `following` | `ManyToManyField('self', symmetrical=False)` | Relación asimétrica de seguimiento. `symmetrical=False` significa que si A sigue a B, B no sigue a A automáticamente. `related_name='followers'` permite acceder a `user.followers.all()`. |

**¿Por qué asimétrica?** En redes sociales como Instagram, seguir es unilateral. No es como "amistad" donde la relación es mutua.

### `posts.Post` — Publicación

| Campo | Tipo | Propósito |
|---|---|---|
| `user` | `ForeignKey(User, on_delete=CASCADE)` | Autor de la publicación. `CASCADE` elimina posts si se borra el usuario. |
| `image` | `ImageField(upload_to='posts/')` | Imagen de la publicación. Campo obligatorio. |
| `caption` | `TextField(max_length=1000, blank=True)` | Descripción opcional de la publicación. |
| `created_at` | `DateTimeField(auto_now_add=True)` | Fecha de creación. Se asigna automáticamente al crear. |
| `likes` | `ManyToManyField(User, related_name='liked_posts')` | Usuarios que dieron like. `blank=True` permite 0 likes. `related_name='liked_posts'` permite `user.liked_posts.all()`. |

**Meta:** `ordering = ["-created_at"]` — las publicaciones más recientes primero.

### `comments.Comment` — Comentario

| Campo | Tipo | Propósito |
|---|---|---|
| `post` | `ForeignKey(Post, on_delete=CASCADE, related_name='comments')` | Publicación a la que pertenece el comentario. `related_name='comments'` permite `post.comments.all()`. |
| `user` | `ForeignKey(User, on_delete=CASCADE)` | Autor del comentario (visible). |
| `text` | `CharField(max_length=500)` | Contenido del comentario. |
| `created_at` | `DateTimeField(auto_now_add=True)` | Fecha de creación. |

**Meta:** `ordering = ["created_at"]` — orden cronológico ascendente.

**¿Por qué `CharField` en vez de `TextField` para text?** Para limitar longitud a 500 caracteres, mientras que `TextField` no tiene límite fijo por defecto.

### `confessions.AnonymousConfession` — Confesión Anónima

| Campo | Tipo | Propósito |
|---|---|---|
| `user` | `ForeignKey(User, on_delete=SET_NULL, null=True, related_name='confessions')` | Autor real (oculto al público). `SET_NULL` conserva la confesión aunque el usuario se borre. |
| `content` | `TextField(max_length=2000)` | Contenido de la confesión. |
| `created_at` | `DateTimeField(auto_now_add=True)` | Fecha de creación. |
| `likes` | `ManyToManyField(User, related_name='liked_confessions')` | Likes dados por usuarios (visibles). |

**¿Por qué `SET_NULL` en vez de `CASCADE`?** Para preservar el anonimato: si un usuario se da de baja, sus confesiones no se eliminan, y no se pierde el hilo de comentarios.

### `confessions.AnonymousComment` — Comentario Anónimo

| Campo | Tipo | Propósito |
|---|---|---|
| `confession` | `ForeignKey(AnonymousConfession, on_delete=CASCADE, related_name='comments')` | Confesión a la que responde. `CASCADE` elimina comentarios si la confesión se borra. |
| `text` | `CharField(max_length=500)` | Contenido. Sin autor asociado — es verdaderamente anónimo. |
| `created_at` | `DateTimeField(auto_now_add=True)` | Fecha de creación. |

**¿Por qué este modelo no tiene `user`?** Porque los comentarios anónimos son 100% anónimos, a diferencia de las confesiones que almacenan internamente al autor para moderación.

### `chat.ChatMessage` — Mensaje de Chat

| Campo | Tipo | Propósito |
|---|---|---|
| `sender` | `ForeignKey(User, on_delete=CASCADE, related_name='sent_messages')` | Usuario que envió el mensaje. |
| `receiver` | `ForeignKey(User, on_delete=CASCADE, related_name='received_messages')` | Usuario que recibe el mensaje. |
| `message` | `TextField` | Contenido del mensaje (sin límite fijo). |
| `is_read` | `BooleanField(default=False)` | Flag de leído/no leído. Se marca `True` cuando el receptor abre la conversación. |
| `timestamp` | `DateTimeField(auto_now_add=True)` | Fecha y hora del envío. |

**Meta:** `ordering = ["timestamp"]` — orden cronológico.

**¿Por qué `TextField` para message?** Porque los mensajes de chat pueden tener longitud variable, sin un límite predecible.

---

## 4. Views — Vistas (Lógica de Negocio)

### `accounts.views`

#### `register(request)`
- **Método GET:** Renderiza `accounts/register.html` con `UserRegisterForm`.
- **Método POST:** Valida el formulario, crea el usuario, inicia sesión automáticamente (`login(request, user)`), muestra mensaje de éxito y redirige al feed.
- **Decorador:** Ninguno (accesible sin autenticación).

#### `profile(request, username)`
- Busca el usuario por `username` con `get_object_or_404`.
- Obtiene sus posts y determina si `request.user` lo sigue (`is_following`).
- Pasa `profile_user` (distinto de `user` para evitar confusión), `posts`, e `is_following`.
- **Decorador:** `@login_required`.

#### `edit_profile(request)`
- **GET:** Formulario prellenado con datos actuales (`instance=request.user`).
- **POST:** Valida y guarda, redirige al perfil.
- Usa `UserProfileForm` que solo expone avatar, bio, github_url, linkedin_url (no username ni email).
- **Decorador:** `@login_required`.

#### `follow(request, username)`
- **Toggle:** Si ya lo sigue → lo deja de seguir. Si no → lo sigue.
- Previene auto-seguimiento (`target != request.user`).
- Redirige al perfil del usuario objetivo.
- **Decorador:** `@login_required`.

#### `followers_list(request, username)` / `following_list(request, username)`
- Obtienen `user.followers.all()` o `user.following.all()`.
- Ambas reusan la misma template `followers_list.html` con `title` variable.
- **Decorador:** `@login_required`.

### `posts.views`

#### `feed(request)`
- **GET:** Filtra `Post` por usuarios que `request.user` sigue (`user__in=following`). Usa `select_related('user')` y `prefetch_related('likes', 'comments')` para optimizar queries (evita N+1).
- **POST:** Crea nueva publicación con imagen y caption opcional.
- Es la vista principal de la app (raíz del sitio).
- **Decorador:** `@login_required`.

**Optimización ORM:** `select_related` hace JOIN para user (ForeignKey). `prefetch_related` hace queries separadas para likes y comments (ManyToMany y reverse FK), evitando consultas repetitivas en el template.

#### `like_post(request, post_id)`
- Toggle de like. Usa `request.user in post.likes.all()` para verificar estado actual.
- Redirige a `HTTP_REFERER` (la página desde donde se hizo clic).
- **Decorador:** `@login_required`.

#### `delete_post(request, post_id)`
- Elimina publicación solo si `post.user == request.user`.
- **Decorador:** `@login_required`.

### `comments.views`

#### `add_comment(request, post_id)`
- Toma `text` del POST, crea Comment, redirige a referer.
- Valida que `text` no esté vacío.
- **Decorador:** `@login_required`.

#### `delete_comment(request, comment_id)`
- Elimina comentario solo si `comment.user == request.user`.
- **Decorador:** `@login_required`.

### `confessions.views`

#### `confessions_list(request)`
- Lista todas las confesiones con `prefetch_related('likes', 'comments')`.
- Renderiza `confessions/list.html`.
- **Decorador:** `@login_required`.

#### `create_confession(request)`
- **POST:** Crea `AnonymousConfession` con `user=request.user` (almacenado internamente, nunca mostrado).
- Valida contenido no vacío.
- **Decorador:** `@login_required`.

#### `like_confession(request, confession_id)`
- Toggle de like en confesiones.
- **Decorador:** `@login_required`.

#### `add_comment(request, confession_id)`
- Crea `AnonymousComment` (sin usuario asociado — completamente anónimo).
- **Decorador:** `@login_required`.

### `chat.views`

#### `chat_list(request)`
- Busca IDs de usuarios con los que `request.user` ha intercambiado mensajes (como sender o receiver).
- Filtra `User.objects.filter(id__in=chat_user_ids)` para obtener los objetos completos.
- Renderiza `chat/list.html`.
- **Decorador:** `@login_required`.

#### `conversation(request, username)`
- Busca el otro usuario por `username`.
- Filtra mensajes donde `(sender=user, receiver=other)` OR `(sender=other, receiver=user)` usando `Q` objects.
- Marca mensajes no leídos como leídos (`is_read=True`) si el otro usuario era el sender.
- **POST:** Crea nuevo `ChatMessage` y redirige a la misma conversación (para evitar re-POST).
- Renderiza `chat/conversation.html`.
- **Decorador:** `@login_required`.

---

## 5. Template Tags — Sistema de Plantillas Django

Los templates usan el motor **Django Template Language (DTL)**. No usa Jinja2. Aquí están todos los tags y filtros utilizados:

### Tags de Bloque y Herencia

| Tag | Uso | Explicación |
|---|---|---|
| `{% extends "base.html" %}` | Hereda de una plantilla base | Toda página carga la estructura de `base.html` (nav, messages, footer) y solo sobreescribe los bloques. |
| `{% block title %}{% endblock %}` | Define sección remplazable | `base.html` tiene `{% block title %}{% endblock %}` dentro del `<title>`. Cada hijo agrega su sufijo, ej: `{% block title %} — Feed{% endblock %}` → `<title>BootcampConnect — Feed</title>`. |
| `{% block content %}{% endblock %}` | Bloque principal | Todo el contenido específico de cada página va dentro de este bloque. |

### Tags de Variables

| Tag | Uso | Explicación |
|---|---|---|
| `{{ variable }}` | Imprime valor de variable | Ejs: `{{ post.caption }}`, `{{ user.username }}`, `{{ confession.content }}`. |
| `{{ field.errors }}` | Errores de validación | Django renderiza automáticamente errores del formulario como lista `<ul class="errorlist">`. |
| `{{ field.help_text }}` | Texto de ayuda del campo | Muestra las ayudas de validación (requisitos de contraseña, formato de username). |

### Tags de Control de Flujo

| Tag | Uso | Explicación |
|---|---|---|
| `{% if condition %}...{% endif %}` | Condicional | Ejs: `{% if user.is_authenticated %}`, `{% if post.user.avatar %}`, `{% if user in post.likes.all %}`. |
| `{% if ... %}...{% else %}...{% endif %}` | Condicional con else | Usado para avatar: si tiene imagen la muestra, si no, muestra inicial del username. También para botón seguir/dejar de seguir. |
| `{% for item in list %}...{% endfor %}` | Iteración | Itera publicaciones: `{% for post in posts %}`, comentarios: `{% for comment in post.comments.all %}`, confesiones, usuarios en listas de seguidores. |
| `{% empty %}` | Caso vacío | Dentro de `{% for %}`, se ejecuta si la lista está vacía. Muestra mensajes como "No hay publicaciones aún." |
| `{% with var=value %}` (no usado, pero implícito en variables) | Asignación temporal | Las variables se pasan desde la vista directamente al contexto del template. |

### Tags de URLs

| Tag | Uso | Explicación |
|---|---|---|
| `{% url 'name' %}` | Genera URL por nombre | Ej: `{% url 'feed' %}` → `/`, `{% url 'login' %}` → `/accounts/login/`. |
| `{% url 'name' arg %}` | URL con argumento | Ej: `{% url 'profile' post.user.username %}` → `/perfil/diego/`, `{% url 'like_post' post.id %}` → `/like/42/`. |
| `{% url 'follow' u.username %}` | Seguir usuario dinámico | Genera URL de follow para cada usuario en la lista. |

### Tags de Formularios

| Tag | Uso | Explicación |
|---|---|---|
| `{% csrf_token %}` | Token CSRF | Obligatorio en todo formulario POST. Django lo valida contra la cookie de sesión. Previene ataques CSRF (Cross-Site Request Forgery). |
| `{{ form.as_p }}` | Renderiza formulario como párrafos | Usado en `edit_profile.html`. Genera automáticamente labels, inputs y errores envueltos en `<p>`. |
| `{% for field in form %}` | Itera campos manualmente | Usado en `register.html` y `login.html` para tener control total del HTML. Accede a `field.label`, `field.name`, `field.id_for_label`, `field.errors`, `field.help_text`. |

### Filtros de Template

| Filtro | Uso | Explicación |
|---|---|---|
| `{{ value|first }}` | Primer caracter | `{{ "diego"|first }}` → `"d"`. Usado para avatar por defecto: `{{ profile_user.username|first|upper }}`. |
| `{{ value|upper }}` | Mayúsculas | `{{ "d"|upper }}` → `"D"`. Combinado con `first` para mostrar inicial del nombre. |
| `{{ value|date:"d/m/Y" }}` | Formato de fecha | `d`=día 2 dígitos, `m`=mes 2 dígitos, `Y`=año 4 dígitos. Ej: `{{ post.created_at|date:"d/m/Y H:i" }}` → `"16/05/2026 14:30"`. |
| `{{ value.count }}` | Cuenta de queryset | `{{ post.likes.count }}` ejecuta `COUNT(*)` en DB (eficiente). `{{ post.comments.count }}` igual. |
| `{{ value.url }}` | URL de archivo | `{{ post.image.url }}` → `/media/posts/imagen.jpg`. `{{ post.user.avatar.url }}` → `/media/avatars/avatar.png`. |

### Tags CSRF en Formularios Manuales

En `feed.html`, `confessions/list.html` y `chat/conversation.html` los formularios no usan `{{ form }}` sino inputs escritos a mano con `{% csrf_token %}`. Esto es porque no se usa un `ModelForm` sino que se procesan los datos directamente en la vista con `request.POST.get("campo")`.

---

## 6. Relaciones entre Modelos (Diagrama)

```
User (accounts)
  ├── avatar, bio, github_url, linkedin_url
  ├── following ──ManyToMany──> User (self, asimétrico)
  │       related_name="followers"
  │
  ├── posts ──ForeignKey──> Post
  ├── liked_posts ──ManyToMany──> Post (a través de Post.likes)
  ├── confessions ──ForeignKey──> AnonymousConfession (oculto)
  ├── liked_confessions ──ManyToMany──> AnonymousConfession
  ├── sent_messages ──ForeignKey──> ChatMessage
  └── received_messages ──ForeignKey──> ChatMessage

Post
  ├── user ──ForeignKey──> User
  ├── comments ──ForeignKey──> Comment
  └── likes ──ManyToMany──> User

Comment
  ├── post ──ForeignKey──> Post
  └── user ──ForeignKey──> User

AnonymousConfession
  ├── user ──ForeignKey──> User (SET_NULL, oculto)
  ├── likes ──ManyToMany──> User
  └── comments ──ForeignKey──> AnonymousComment

AnonymousComment
  └── confession ──ForeignKey──> AnonymousConfession

ChatMessage
  ├── sender ──ForeignKey──> User
  └── receiver ──ForeignKey──> User
```

---

## 7. Seguridad y Privacidad (Anonimato)

La sección anónima tiene capas de protección:

1. **Nunca se retorna el autor** en las vistas de confesiones. El template solo renderiza `"Autor: Anónimo"`.
2. **`AnonymousComment` no tiene campo `user`** — es 100% anónimo, ni siquiera internamente.
3. **`AnonymousConfession.user`** existe solo para moderación administrativa vía `/admin/`.
4. Las vistas de confesiones nunca serializan ni exponen el campo `user`.

---

## 8. Cómo Ejecutar

```bash
cd bootcampconnect
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
