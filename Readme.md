# User Model Creation

- [x] Creating a custom `User` model by extending Django's `AbstractUser` class.
- [x] Overriding the default fields:
    - [x] Replacing Django's default integer `id` with a UUID using `UUIDField`.
    - [x] Making `username` a `SlugField`.
    - [x] Making `username` unique.
    - [x] Making `email` unique.
- [x] Configuring authentication:
    - [x] Setting `USERNAME_FIELD = "email"` to use email as the login identifier.
    - [x] Setting `REQUIRED_FIELDS = ["username"]` to require a username when creating a superuser.
- [x] Overriding the `save()` method:
    - [x] Using Django's `slugify()` function to convert usernames into URL-friendly slugs before saving.
    - [x] Calling `super().save()` to execute Django's original save functionality.
- [x] Overriding the `__str__()` method to return the username.

# User Admin Customization

- [x] Importing Django's built-in `UserAdmin` class.
- [x] Registering the custom `User` model using `@admin.register(User)`.
- [x] Extending `UserAdmin` to retain Django's default user administration functionality.
- [x] Customizing the user list display using `list_display`:
    - [x] Displaying UUID (`id`).
    - [x] Displaying `username`.
    - [x] Displaying `email`.
    - [x] Displaying staff status (`is_staff`).
    - [x] Displaying superuser status (`is_superuser`).
    - [x] Displaying account status (`is_active`).
- [x] Configuring `search_fields`:
    - [x] Enabling user searches by username.
    - [x] Enabling user searches by email.
- [x] Configuring `list_filter`:
    - [x] Filtering users by staff status.
    - [x] Filtering users by superuser status.
    - [x] Filtering users by active status.
    - [x] Filtering users by date joined.
- [x] Configuring `ordering`:
    - [x] Displaying recently registered users first using `-date_joined`.
- [x] Customizing the user edit page using `fieldsets`:
    - [x] Account Information.
    - [x] Personal Information.
    - [x] Permissions.
    - [x] Important Dates.