# Django Practice

Hi, I'm Zarish. This is the repo where I learned Django, one chapter at a time, from 6 October to 30 November 2026. I've finished it now: 110 chapters, starting from installing Django and ending with profiling requests with Django Silk, plus four small projects where I put things together.

Every `ChNN` folder is a small separate project for one topic. I wrote the code, ran it, got errors, fixed them, and committed. So the code here is learner code: you'll find commented-out lines where I tried something one way and then another. I left them in on purpose, because that's how I understood things.

If you're learning Django too, you can follow it in the same order. Every chapter has a short note below about what I did in it, and at the end there's a list of mistakes I made that I wish someone had warned me about. A good way to practise with it: read a chapter's note, try to build the same thing yourself, and open my code when you get stuck.

## What's in here

I started with the basics (projects, apps, views, URLs and templates), then did models and the admin panel, forms, and authentication with my own user model, email activation and roles. After that came cookies, sessions and caching, signals and middleware, a lot of ORM queries and relationships, and async Django.

The second half is mostly class-based views, including the whole login and roles part again with mixins and decorators. Then JSON responses and a small API used with `fetch`, making pages ask the database less, pagination, logging, more than one database, and some tools: `manage.py` commands, django-extensions, Faker, Django Debug Toolbar and Django Silk.

Everything uses Python 3.13 and Django 6.1.

## Where to look first

If you don't want to go through all 110 folders, these show the most:

- [BookReviewCBV](BookReviewCBV): a book library with class-based views. Add, edit and delete books with cover images, search and filters, messages, and a "recently viewed" list in the session.
- [Ch42](Ch42): my first login system, with function views. My own user model that logs in with email, an activation link that expires after 15 minutes, password reset with an HTML email, and emails sent in the background.
- [Ch89](Ch89): the same idea with class-based views, plus customers and sellers. Sellers only ever see and change their own products, and the permissions are given in code.
- [Ch98](Ch98): a product page that adds, edits and deletes products without reloading, by talking to a JSON API with `fetch`.
- [Ch100](Ch100): one page going from 18 database queries down to 2 with `select_related` and `prefetch_related`.
- [Ch110](Ch110): Django Silk set up like on a real site: `DEBUG` off, WhiteNoise for static files, Silk pages only for staff, and its own database.

## How the folders work

- Each chapter has its own project and its own virtual environment, so breaking one chapter never broke the others. The virtual environments and databases aren't uploaded.
- Chapters build on each other, so the order below is the order I'd recommend.
- From Ch56 onwards I used the same 10 students (same names, cities and marks) in every database chapter, so it's easy to compare what each query returns.
- The generic class-based view chapters (Ch80–Ch86) use a small `Student` model again (name plus roll, course, email or password), so the views are easy to compare.
- From Ch101 onwards most chapters use the same small `blog` app with a `Post` model (title, desc, publish date), so the topic of the chapter is the only new thing.
- Some folders (Ch19, Ch38(b), Ch42–Ch45, Bistro and BookReview) have a `z_dev` folder. That's where I ran the Tailwind CLI (`npm install`, then `npm run build` or `npm run watch`). The finished CSS file is already in `static`, so you only need Node if you want to change the styles.
- `Bistro`, `BookReview`, `BookReviewCBV` and `underconst` are the small projects. There's more about them after the chapter list.

## How to run a chapter

```bash
cd Ch42
python -m venv venv
venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

On macOS/Linux, activate with `source venv/bin/activate` instead.

Every chapter starts with an empty database, so add some data through admin (or the Django shell) to see something on the pages.

Some chapters need one more package. If you get `ModuleNotFoundError`, it's one of these:

- Ch17: `django-bootstrap5`
- Ch18: `django-tailwind`
- Ch38 and BookReviewCBV: `pillow` (for image uploads)
- Ch38(b): `django-ckeditor-5`
- Ch42–Ch45 and Ch87–Ch90: `python-dotenv`
- Ch69: `daphne`
- Ch70–Ch76 and Ch93: `uvicorn`, plus `httpx` for Ch71, and `httpx` and `requests` for Ch93
- Ch74 and Ch110: `whitenoise`
- Ch106 and Ch107: `django-extensions`, plus `Faker` for Ch107
- Ch108: `django-debug-toolbar`
- Ch109 and Ch110: `django-silk`
- underconst: `python-decouple`

Ch1, Ch2, Ch71 and Ch72 also have a `requirements.txt`.

A few chapters need a bit more:

- The async chapters run with Uvicorn instead of `runserver`, for example `uvicorn Ch75.asgi:application --reload`.
- The email chapters (Ch42–Ch45 and Ch87–Ch90) send real emails if you put your own Gmail address and App Password in a `.env` file next to `manage.py` (`GMAIL_ADDRESS` and `GMAIL_APP_PASSWORD`). Without it, the emails are printed in the terminal, so you can still copy the activation and reset links from there.
- Ch104 and Ch110 keep their data in more than one database, so `migrate` has to run once for each. The commands are in their notes below.
- Ch110 runs with `DEBUG = False`, so run `python manage.py collectstatic` before starting it.
- underconst needs a `.env` file with `MAINTENANCE_BYPASS_KEY=` and any word you like, or its pages show an error.

## Chapter list

### Basics (Ch1–Ch10)

- **Ch1:** Made a virtual environment and installed Django. That's all, and it's the first step every chapter after this repeats.
- **Ch2–Ch4:** Created my first projects with `django-admin startproject` and looked at what each generated file is for (`settings.py`, `urls.py`, `manage.py`). Ch3 is where I ran `migrate` for the first time.
- **Ch5:** Created two apps (`app1`, `app2`) inside one project and added them to `INSTALLED_APPS`.
- **Ch6:** First views (`learn_python`, `math`) returning simple responses, and connecting them in `urls.py`.
- **Ch7–Ch8:** Views in two different apps (home, about pages) and giving each app its own `urls.py`, joined in the project with `include()`.
- **Ch9:** Added a third app (`course`) to see how a project grows.
- **Ch10:** Two apps that make sense together: `course` and `fees`.

### Templates and styling (Ch11–Ch21)

- **Ch11:** Moved from returning text to rendering HTML templates.
- **Ch12:** Sent data from a view to a template with a context dictionary, and showed student details with variables, `{% for %}` and `{% if %}`.
- **Ch13:** Static files: a `static` folder, `{% load static %}` and linking CSS, JavaScript and images.
- **Ch14:** Template inheritance: one `base.html` with `{% block %}`, and other pages that `{% extends %}` it, so the navbar is written once.
- **Ch15:** Inheritance again, this time with static files in the base template.
- **Ch16:** Bootstrap: I put its CSS and JS files in the `static` folder, linked them in the base template and styled the pages with its classes.
- **Ch17:** Bootstrap again, this time with the `django-bootstrap5` package (`{% load django_bootstrap5 %}` and tags like `{% bootstrap_alert %}`).
- **Ch18:** Tailwind CSS with the `django-tailwind` package, which adds a `theme` app and the `{% tailwind_css %}` tag.
- **Ch19:** Tailwind with the Tailwind CLI instead (in a `z_dev` folder), which builds one CSS file from only the classes I used.
- **Ch20:** Links with `{% url 'name' %}` instead of typing paths, so changing a URL doesn't break links.
- **Ch21:** Splitting pages into small parts (like a navbar) and adding them with `{% include %}`.

### Models and admin (Ch22–Ch26)

- **Ch22:** My first model (`Profile`) and turning it into a table with `makemigrations` and `migrate`.
- **Ch23:** Reading data in views: `all_data` shows every row, `single_data` gets one row.
- **Ch24:** The built-in admin panel and `createsuperuser`.
- **Ch25:** Registering models (`Profile`, `Result`) in `admin.py` so they show in admin.
- **Ch26:** Making the admin list readable with `list_display`.

### Forms (Ch27–Ch40)

- **Ch27:** Form API basics: `Registration` and `Login` forms made with `forms.Form` and shown with `{{ form }}`.
- **Ch28:** Rendering each field by hand (labels, inputs and errors) instead of the whole form at once.
- **Ch29:** A `DemoForm` with lots of field types, field arguments (`required`, `initial`, `help_text`…) and widgets.
- **Ch30:** A form that actually submits: `request.method == 'POST'`, `is_valid()`, `cleaned_data`, then a success page.
- **Ch31:** Validation two ways: `clean_<field>()` for one field and `clean()` for checking fields together.
- **Ch32:** Built-in validators and writing my own validator functions.
- **Ch33:** Custom error messages and how errors are displayed.
- **Ch34:** Saving form data to a `Student` model. Then I changed a few lines in the same view to update a row (saving with an `id` that already exists changes that row) and to delete one.
- **Ch35:** `ModelForm`, which builds the form from the model so I don't repeat the fields.
- **Ch36:** ModelForm inheritance: one `Person` model, and `StudentRegistration` / `TeacherRegistration` forms that share fields.
- **Ch37:** My own template filter (`iamToweare`) in `templatetags`, plus Django's built-in filters.
- **Ch38:** A bigger form practice: a candidate profile with an image upload and a file upload (`ImageField`, `FileField`, `MEDIA_URL`, `MEDIA_ROOT`) and a details page.
- **Ch38(b):** CKEditor 5 (the `django-ckeditor-5` package), a rich-text editor for a blog `Post` (bold, lists, images inside the text).
- **Ch39:** Dynamic URLs: `<int:id>`, `<slug:subject>`, `<str:name>`, more than one value in one URL, and my own path converter for roll numbers like `2024-CS-001`.
- **Ch40:** Messages framework: `messages.success` and `messages.error` after saving or deleting a student, every message level, and custom `MESSAGE_TAGS`.

### Authentication (Ch41–Ch45)

- **Ch41:** Built-in users, groups and permissions, all managed from admin.
- **Ch42:** My own authentication system with function-based views, in three apps (`accounts`, `customer`, `seller`):
  - a custom `User` model that logs in with email instead of username
  - after registering, an activation link is emailed, and it stops working after 15 minutes
  - login (with a safe `next` redirect), logout, change password
  - forgot password and reset password, with a styled HTML email
  - Gmail SMTP settings kept in a `.env` file, and emails sent in a background thread so the page doesn't wait
- **Ch43:** Limiting pages by role. I wrote decorators like `customer_required` and `seller_required` in a `core` app and used them on views.
- **Ch44:** Role-based registration (sign up as a customer or a seller) with a few extra security checks.
- **Ch45:** Giving permissions in code. A config file says which role gets which permissions, and they're added when a user registers. Customers can only view products; sellers can add, edit and delete them. Buttons in the templates are hidden with `perms` too.

Ch42–Ch45 are all function-based views. I did the same idea again with class-based views in Ch87–Ch90 (see below).

### Cookies, sessions, caching (Ch46–Ch52)

- **Ch46:** Cookies: `set_cookie`, reading them from `request.COOKIES`, expiry with `max_age` and `expires`, signed cookies, and deleting. There's a `readme.txt` in this folder about `set_cookie`.
- **Ch47:** Database sessions: set, get, delete one key, `flush()`, `clear_expired()`, test cookies, and session methods used in both views and templates.
- **Ch48:** The same with file-based sessions.
- **Ch49:** Per-site caching with the cache middleware.
- **Ch50:** Per-view caching with `@cache_page`.
- **Ch51:** Caching only part of a template with `{% cache %}` (good for seeing how long a cached block stays).
- **Ch52:** The low-level cache API: `cache.get`, `cache.set`, `get_or_set`, and versions.

### Signals and middleware (Ch53–Ch55)

- **Ch53:** Built-in signals with `@receiver`: login, logout, login failed, `pre_save`/`post_save`, `pre_delete`/`post_delete`, `pre_init`/`post_init`, `pre_migrate`/`post_migrate`, and request started, finished and exception.
- **Ch54:** Making and sending my own signals.
- **Ch55:** Middleware: a function middleware, class middlewares, several of them at once to see the order (in top to bottom, out bottom to top), and the hooks `process_view`, `process_exception` and `process_template_response`.

### Database queries (Ch56–Ch63)

All of these use the same 10 students, so you can compare results.

- **Ch56:** Methods that return a QuerySet: `all`, `filter`, `exclude`, `order_by`, `reverse`, `values`, `values_list`, `distinct`, `dates`, `only`, `defer`, and `union`, `intersection` and `difference` with a `Teacher` table. Each one also prints its SQL.
- **Ch57:** Methods that return something else: `get`, `first`, `last`, `latest`, `exists`, `count`, `in_bulk`, `aggregate`, `create`, `get_or_create`, `update_or_create`, `bulk_create`, `update`, `delete`.
- **Ch58:** Field lookups: `exact`, `iexact`, `contains`, `icontains`, `startswith`, `endswith`, `in`, `range`, `gt`/`gte`/`lt`/`lte`, date parts (`year`, `month`, `week_day`, `quarter`…), `isnull`, `regex`.
- **Ch59:** `aggregate()` with `Avg`, `Sum`, `Min`, `Max`, `Count`, and `annotate()` to make a report per city.
- **Ch60:** `Q` objects for OR (`|`), AND (`&`) and NOT (`~`), and building a search filter in a loop.
- **Ch61:** Limiting results with slicing (`[:5]`, `[5:10]`) and why negative slicing isn't allowed.
- **Ch62:** Model inheritance three ways: an abstract `BaseModel` shared by `Student`, `Teacher` and `Contractor`, multi-table inheritance (`Candidate` from `ExamCenter`), and a proxy model (`DiscountedProduct`) that uses the same table as `Product` with its own ordering.
- **Ch63:** Model managers: renaming `objects` and writing a custom manager.

### Relationships (Ch64–Ch67)

- **Ch64:** One to one: a `Profile` for each `User`, trying different `on_delete` options and `limit_choices_to`, and a `Like` model that inherits from `Page` with `parent_link`.
- **Ch65:** Many to one with `ForeignKey`: one user, many posts.
- **Ch66:** Many to many: many users linked to many songs, and showing the users in admin.
- **Ch67:** All three in one app (users, pages, posts, songs) with a page for each, and filters that go across models like `user__page__pcat` or `post__isnull`.

### Context processors (Ch68)

- **Ch68:** Context processors: the site name, a cart count read from the session, and a "Hello, user" greeting available in every template without sending them from any view.

### Async Django (Ch69–Ch76)

- **Ch69:** Running Django on ASGI with Daphne (added to `INSTALLED_APPS`, then `runserver` uses it).
- **Ch70:** Running Django with Uvicorn: `uvicorn Ch70.asgi:application --reload`. I also wrote my own `manage.py` command, `python manage.py runuvicorn`, that starts it for me.
- **Ch71:** A sync view and an async view that both call an API 5 times. The sync one calls one by one; the async one calls all 5 together with `httpx` and `asyncio.gather`, and returns the time each took.
- **Ch72:** `sync_to_async` (using the normal ORM from an async view) and `async_to_sync`, plus serving static files from `urls.py`.
- **Ch73:** Fixing missing CSS on Uvicorn with `ASGIStaticFilesHandler` in `asgi.py`.
- **Ch74:** The same fix with WhiteNoise in `settings.py`.
- **Ch75:** The async ORM: `async for`, `acount()`, `afirst()` and others. `note.txt` lists which ORM calls work in async views and which don't.
- **Ch76:** Async middleware: a function middleware and a class middleware that are async only (`sync_capable` / `async_capable`, `markcoroutinefunction`), and a hybrid one that works under both `runserver` and Uvicorn. Tested with an async view that waits one second.

### Class-based views (Ch77–Ch86)

- **Ch77:** My first class-based views with the base `View` class. I wrote the same pages (home, about, contact with a form, news) first as function views, then as classes with `get()` and `post()`, and connected them with `.as_view()`. The contact form shows a thank-you page after a valid submit. One `NewsView` class serves two templates by changing `template_name` in `as_view()`.
- **Ch78:** `TemplateView`: `template_name`, sending data with `get_context_data()` (and why `super()` comes first), `extra_context`, and URL values arriving in `kwargs`. Pages like home, about, contact and profile, some with their own class and some with `TemplateView` straight in `urls.py`.
- **Ch79:** `RedirectView`: redirecting to a fixed `url`, to a URL name with `pattern_name`, temporary (302) vs `permanent=True` (301), carrying URL values over, keeping `?q=` with `query_string=True`, and working out the address in `get_redirect_url()`.
- **Ch80:** The first generic view, `ListView`. With only `model = Student` it already finds the rows and the template (`myapp/student_list.html`). Then I changed it step by step: `template_name`, `template_name_suffix`, `ordering`, `context_object_name`, `get_queryset()` to keep only some rows, `get_context_data()` to send a second list, and `get_template_names()` to pick the template from a cookie (I set it from the browser console with `document.cookie = "user=Umar"`).
- **Ch81:** `DetailView`: shows one row, and the `pk` comes from the URL (`<int:pk>`). Also `pk_url_kwarg` (when the URL calls it `id`) and `template_name_suffix` (`_info` instead of `_detail`).
- **Ch82:** `FormView` with a contact form: `form_class`, `template_name`, `success_url`, `initial`, `form_valid()` (where I save the data into a `Contact` model), `form_invalid()` and `get_context_data()`.
- **Ch83:** `CreateView`: `model` and `fields`, or a `ModelForm` as `form_class` with Bootstrap classes in `widgets`. After saving it goes to `success_url` or to the model's `get_absolute_url()`.
- **Ch84:** `UpdateView`: the same form template as create, filled with the row found by `pk`. A password box is empty by default, so I used `render_value=True` for it.
- **Ch85:** `DeleteView`: a GET shows the "are you sure?" page (`student_confirm_delete.html`) and a POST deletes the row. It needs a `success_url`, written with `reverse_lazy`, because the row is gone and there is nothing to go back to.
- **Ch86:** A CRUD project with all five generic views on one `Student` model (name, email, roll): list, detail, add, edit and delete, with one `student_form.html` shared by add and edit, and a `base.html` with Bootstrap.

### Authentication with class-based views (Ch87–Ch90)

- **Ch87:** The Ch42 idea again, but with class-based views and less code, in three apps (`accounts`, `customer`, `seller`):
  - a custom user model built from `AbstractBaseUser`, with my own `BaseUserManager` (`create_user` and `create_superuser`), the `has_perm` and `has_module_perms` methods the admin asks for, and two extra fields, `is_customer` and `is_seller`, set with `AUTH_USER_MODEL`
  - customer and seller sign up with `CreateView` and a `UserCreationForm`, and each kind of user goes to their own dashboard after login
  - login with the **email** (`USERNAME_FIELD = 'email'`), and `LogoutView` (logout has to be a POST)
  - change password with the old password (`PasswordChangeView`) and forgot password by email (`PasswordResetView` and the three pages after it), with an HTML email card
  - Gmail settings read from a `.env` file with `python-dotenv`; without the file the emails are printed in the terminal instead
  - I left the login rules (mixins) out in this chapter, so the dashboards are open to anyone who knows the address. Ch88 fixes that.
- **Ch88:** Ch87 again (same three apps, with a fresh database) with mixins that restrict each dashboard to one role:
  - `CustomerRequiredMixin` and `SellerRequiredMixin` in `accounts/mixins.py`. Each one combines `LoginRequiredMixin` with `UserPassesTestMixin`, whose `test_func()` checks `is_customer` or `is_seller`
  - the mixin is written before the view (`class CustomerDashboardView(CustomerRequiredMixin, TemplateView)`), so the login is checked first and the role second
  - a visitor who isn't logged in is sent to the login page; a logged in user with the wrong role gets a 403 page (my own `403.html`) with a button back to their own dashboard
- **Ch89:** Ch88 again, but now the two roles have something to do: products. Sellers get their own pages to add, edit and delete products, and they only ever see their own. If a seller types the address of somebody else's product, they get a 404. Customers get a small shop window where they can browse all the products and open one.
  - the rules come from permissions I give in code: customers can only view products, sellers can view, add, change and delete. The views check them with `PermissionRequiredMixin` and `permission_required`
  - my user model doesn't use `PermissionsMixin`, so I wrote `has_perm()` and `has_perms()` myself
  - the navbar uses `perms` in the template to hide links that a person isn't allowed to use
- **Ch90:** The same role rules as Ch88 (no products this time), but written as decorators instead of mixins. I wrote `customer_required`, `seller_required` and `anonymous_required` in `accounts/decorators.py`.
  - a decorator made for a function can't go straight on a method of a class, so I used `method_decorator`. On the class I put it on `dispatch`, because every request goes through `dispatch()` first, so one line covers `get()` and `post()` together
  - I tried stacking two decorators, giving them as a list, and putting `never_cache` on just one method (the home page `get()`), so the back button doesn't show a logged in page after logout
  - the sign up pages use `anonymous_required`: if you're already logged in, you're sent home instead of seeing the form

### Built-in authentication (Ch91–Ch92)

Django already comes with the views for login, logout and passwords, so in these two chapters I just used them. There's no custom user model, only the normal `User`.

- **Ch91:** I added `django.contrib.auth.urls` to the project's `urls.py`, and that gave me login, logout and the password pages. I made an app called `registration` for my own templates, because the built-in views look for them in a folder called `registration/`. I wrote the login, profile and change password templates. The profile page is where Django sends you after login by default (`/accounts/profile/`). It has a logout button, and that has to be a small POST form, because logout doesn't work with a normal link.
- **Ch92:** The same idea, but this time I wrote the views in my own `urls.py` and gave each one a `template_name`, so my templates can have any name I like (`myapp/login.html`, `password_change.html` and so on).
  - `LoginView`, `LogoutView`, `PasswordChangeView` and `PasswordChangeDoneView` with `.as_view(template_name=...)`
  - a dashboard that needs a login (a `TemplateView` wrapped in `login_required`) with the user's details, a "Change password" button and a logout button
  - `LOGIN_URL`, `LOGIN_REDIRECT_URL` and `LOGOUT_REDIRECT_URL` in `settings.py`: where a visitor is sent to log in, where you land after logging in, and where you land after logging out
  - I also made a `logout.html` page, but it only shows when `LOGOUT_REDIRECT_URL` isn't set. While it is set, logout goes straight to the login page.

### Async class-based views (Ch93)

- **Ch93:** The Ch71 idea again, but with class-based views and run with Uvicorn (`uvicorn Ch93.asgi:application --reload`). Both views call a free API 5 times. `SyncView` uses `requests` and asks one call after another, so it took about 5.4 seconds. `AsyncView` uses `httpx` and `asyncio.gather` to ask all 5 together, so it took about 1.2 seconds. One rule to remember: all the methods in one view class must be the same kind, either all `def` or all `async def`.

### Login required middleware (Ch94)

- **Ch94:** A middleware that makes every page need a login, so none of the views needs `@login_required` or `LoginRequiredMixin`. I wrote it as a class in `myapp/middleware.py`.
  - the important part is the `process_view()` method. Django calls it after it has found which view will answer, so the middleware can look at that view before it runs
  - it asks two questions: is this view marked as open, and is the user logged in? If the answer to both is no, the visitor is sent to the login page with `?next=`, so they come back to the page they wanted after logging in
  - I mark the open pages with `@login_not_required` (on a class it goes on `dispatch` with `method_decorator`, like in Ch90). Django's own login view already has it, so the login page doesn't lock itself out
  - the middleware has to be listed below `AuthenticationMiddleware` in `MIDDLEWARE`, because it needs `request.user`
  - Django also has a ready-made `LoginRequiredMiddleware` that works the same way, with the same decorator

### URL namespaces (Ch95)

- **Ch95:** Three apps in one project (`core`, `customer`, `seller`) to see why URL namespaces exist. `customer` and `seller` both have a page called `dashboard`, and if the names were plain, `{% url 'dashboard' %}` couldn't tell which one I mean (it quietly picks the last one in the list).
  - the fix is one line in each app's `urls.py`: `app_name = 'customer'` and `app_name = 'seller'`. That is the namespace of the app
  - after that I write `{% url 'customer:dashboard' %}` and `{% url 'seller:dashboard' %}`: the namespace, a colon, then the name. A plain `reverse('dashboard')` now fails with `NoReverseMatch`
  - `core` has no `app_name`, so its home page is still just `{% url 'home' %}`
  - the home page links to both dashboards and to the customer profile, and each page prints `request.resolver_match.namespace` and `.view_name`, so it shows which namespace answered

### reverse and reverse_lazy (Ch96)

- **Ch96:** In templates I already use `{% url 'name' %}` to get an address from its name. `reverse()` does the same thing inside Python code, so a view doesn't need the address typed in.
  - in the function views, `reverse('home')` gives `/home/`, and `reverse('product', kwargs={'pk': pk})` gives `/product/5/` (the values for the address go in `kwargs`)
  - the class-based views use `reverse_lazy()`. It gives the same result, but it waits until the address is really needed. That matters when it is written at the top of a class (like `success_url = reverse_lazy('home')`), because the URLs are not loaded yet when Python reads the class
  - the names used are the `name=` values in `urls.py`, so if I change an address there, nothing else breaks

### JSON responses (Ch97)

- **Ch97:** Sending JSON instead of HTML with `JsonResponse`, with a `Product` model (name and price) and 8 dummy products.
  - a dictionary becomes JSON by itself, and `Content-Type: application/json` is set for me
  - a QuerySet can't be sent, so I use `list(Product.objects.values(...))`. A list (not a dictionary) needs `safe=False`, or Django raises `TypeError`
  - a missing product gives `{"error": "Product not found"}` with `status=404`. I used `filter(pk=pk).first()` and an `if`, so there is no `try`/`except`
  - `status=201`, my own header (`response['X-Student-Note'] = ...`) and `json_dumps_params={'indent': 4}` for readable output
  - a `Decimal` price is sent as text (`"899.99"`, with quotes)
  - the same list and detail pages as function views and as class-based views

### CRUD API with AJAX (Ch98)

- **Ch98:** A product page that creates, reads, updates and deletes products without reloading, by talking to a JSON API with `fetch`. I used the `Product` model again, and the page is one `home` view with `base.html` (Bootstrap), `home.html` and `static/myapp/js/script.js`.
  - the API has two views: `ProductAPI` (`get` for the list, `post` to create) and `ProductDetailAPI` (`get`, `put` and `delete` for one product, with the `pk` in the address)
  - the data arrives as JSON text in `request.body`, so I use `json.loads()` and give it to a `ModelForm`. That is the same validation as a normal form: name at least 3 characters and not used by another product, price above 0. A wrong form answers with the errors and `status=400`, and the page writes them under the inputs
  - for an update the form gets `instance=product`, so it changes the row instead of making a new one (and the product's own name doesn't count as a duplicate)
  - in JavaScript: `fetch` with `async` / `await`, `response.ok`, `response.json()`, `JSON.stringify()` and `method: 'POST'`, `'PUT'` or `'DELETE'`
  - the csrf token is read from the hidden input and sent in the `X-CSRFToken` header. Without it Django answers 403
  - the table is filled by JavaScript, with buttons for View (a Bootstrap popup), Edit (fills the form, and the button says "Update") and Delete (asks first). One click listener on the table body handles all of them, because the buttons are made again each time
  - names are written with `escapeHtml()`, so a name like `<b>hi</b>` shows as text

### annotate with related_name (Ch99)

- **Ch99:** `annotate()` across a ForeignKey, with an `Author` and a `Book` (title, author, price, discount) and dummy data: 5 authors and 10 books, one author with no books on purpose. In `Book` the key has `related_name='books'`, and that name is how an `Author` query reaches the books.
  - `Author.objects.annotate(book_count=Count('books'))`, ordered with `order_by('-book_count')`, and filtered on the new name (`filter(book_count__gt=1)`, `filter(book_count=0)`)
  - several at once: `Sum`, `Avg`, `Min` and `Max` of `'books__price'` (two underscores to reach a field of the books)
  - `Count('books', filter=Q(books__discount__gt=0))` counts only the books that match
  - `filter(books__price__gt=12).distinct()` finds authors by their books, and `distinct()` stops an author from showing up once for every matching book
  - the other direction, `author.books.all()`, with `prefetch_related('books')` so the loop doesn't ask the database again for every author
  - an author without books gets `0` from `Count` but `None` from `Sum` and `Avg`

### select_related and prefetch_related (Ch100)

- **Ch100:** Making a page ask the database fewer times. The models are `Author`, `Book` (a ForeignKey to the author, `related_name='books'`) and `Tag`, joined to books with a many-to-many field (`book.tags.all()` and `tag.books.all()`). The dummy data is 6 Urdu authors (spelled in Roman Urdu) with 17 books, and 10 tags with 42 links between books and tags. The home page is a table of every book with its author, its tags and its price.
  - the problem: the template writes `book.author.name` inside a loop, so Django goes back to the database for the author of every book. 17 books made 18 queries (1 for the books and 17 for the authors). This is called the N+1 problem
  - to see it, I wrote a `show_queries()` helper that prints the number of queries and the SQL of each one, from `connection.queries`. That list is only filled while `DEBUG = True`. `reset_queries()` empties it at the start of the view, and `show_queries()` is called after `render()`, because the template makes queries while it builds the page
  - `select_related('author')` fixes the author part. It joins the author table in the same query (`INNER JOIN`), so every book already carries its author. 18 queries became 1. It works for a ForeignKey or a OneToOne
  - then I added a Tags column. `select_related` can't follow a many-to-many, so the page went back to 18 queries (1 for the books joined with their authors, then one tags query for each book)
  - `prefetch_related('tags')` fixes that. It makes one extra query for the tags of all the books at once and matches them to the books in Python, so the page needs 2 queries. It works for many-to-many and for the reverse side of a ForeignKey (`Author.objects.prefetch_related('books')`)
  - so the final line is `Book.objects.select_related('author').prefetch_related('tags')`: a JOIN for the author, one extra query for the tags

### Pagination (Ch101–Ch102)

Showing a long list a few rows at a time, with a `blog` app, a `Post` model (title, desc, publish date) and 45 dummy posts. Both chapters have First, Previous, page number, Next and Last buttons made with Bootstrap, and the posts are ordered newest first, because pagination needs a fixed order.

- **Ch101:** pagination with a function view. `Paginator(posts, 5)` cuts the posts into pages, `request.GET.get('page')` reads `?page=2` from the address, and `get_page()` gives the posts of that page. In the template I loop over `page_obj` and use `has_previous`, `next_page_number`, `paginator.page_range` and so on. `get_page()` never crashes: a word like `abc` shows page 1, and a number that doesn't exist (999 or 0) shows the last page.
- **Ch102:** the same page with class-based views, done two ways.
  - `ListView` with `paginate_by = 7` does everything by itself and sends `page_obj`, `paginator` and `is_paginated` to the template. A wrong page number gives a 404 here, and `?page=last` opens the last page
  - `paginate_orphans = 3` stops a tiny last page. 45 posts in pages of 7 leaves 3 over, so they join page 6 (6 pages, the last with 10 posts, instead of 7 pages with the last having 3). With `Paginator` it's the `orphans=` argument
  - then the same thing at `/paginator/` without `ListView`: a plain `View` class where I use `Paginator` myself in `get()` and send the same variable names, so both pages share one template

### Logging (Ch103)

- **Ch103:** Keeping a record of what the app does with Python's `logging` module, in the terminal and in a file, instead of using `print()`.
  - in the view file, `logger = logging.getLogger(__name__)` makes a logger named `myapp.views`. The home page logs one message at each level: `debug`, `info`, `warning`, `error` and `critical`, from the least serious to the most serious
  - the `LOGGING` setting in `settings.py` has three parts. **Formatters** decide how a line looks. **Handlers** decide where it goes (`console` for the terminal and `file` for a log file). **Loggers** connect a name (`myapp`) to its handlers
  - each handler has its own level. The terminal shows everything from `debug` up, but the file keeps only `warning` and above, so the file stays small
  - `propagate: False` stops the same line being printed twice
  - a format can be written in three styles: `{asctime}` with `'style': '{'`, `%(asctime)s` with `'style': '%'` (the percent way, which is Python's default) and `$asctime` with `'style': '$'`. I left all of them in the settings as comments, and also the long version with `levelname`, `name`, `lineno`, `asctime`, `pathname`, `module`, `funcName`, `filename` and `message`
  - the log files live in a `logs` folder. `settings.py` creates it with `mkdir(exist_ok=True)`, and `logs/` and `*.log` are in `.gitignore`
  - so the file doesn't grow forever, the `file` handler is a `RotatingFileHandler`: when `myapp.log` reaches about 1 MB it starts a new one, keeps 5 old ones (`myapp.log.1` to `myapp.log.5`) and deletes the oldest

### Multiple databases (Ch104)

- **Ch104:** One project that keeps its data in three databases. There's a `blog` app with a `Post` model (title, desc) and a `product` app with a `Product` model (name, price). Django's own tables (users, admin, sessions) stay in `db.sqlite3`, the posts go to `blog_db.sqlite3` and the products go to `product_db.sqlite3`.
  - `DATABASES` in `settings.py` has three names: `default`, `blog_db` and `product_db`
  - a **database router** ([db_router.py](Ch104/Ch104/db_router.py)) picks the database for each app, so I don't have to write `.using('blog_db')` everywhere. `DATABASE_ROUTERS` in the settings switches it on
  - the router has four methods: `db_for_read` (where to read from), `db_for_write` (where to save), `allow_relation` (may two objects be linked) and `allow_migrate` (which tables are created in which database). Returning `None` means "no opinion", and then Django uses `default`
  - a row in one database can't point to a row in another, so `allow_relation` only allows links inside the same database
  - `migrate` works on one database at a time, so after `makemigrations` I run it three times:

    ```bash
    python manage.py migrate
    python manage.py migrate --database=blog_db
    python manage.py migrate --database=product_db
    ```
  - the dummy data is 8 posts and 8 products, and `/blog/` and `/product/` show them in tables. The views just use `Post.objects.all()` and `Product.objects.all()`, and the router reads from the right database

### Useful Django commands (Ch105)

- **Ch105:** The commands that come with Django, run with `python manage.py ...`. There's a `blog` app with a `Post` model (title, desc, publish date) registered in admin, so there is something to try them on. All of them, with what each one does, are written in [commands.md](Ch105/commands.md).
  - `startapp`, `runserver` and `check`: make an app, start the server, and look for mistakes without starting it
  - `makemigrations`, `migrate`, `showmigrations` and `sqlmigrate` for the database tables. `sqlmigrate blog 0001` shows the SQL without running it
  - `createsuperuser` and `changepassword` for admin logins
  - `shell` opens Python with Django ready, and the models are already imported
  - `dumpdata` saves data to a JSON file and `loaddata` loads it back
  - careful with two of them: `flush` deletes all the data, and `migrate blog zero` removes the app's tables along with its data

### django-extensions (Ch106)

- **Ch106:** `django-extensions` is a package that adds a lot of extra `manage.py` commands. I installed it with `pip install django-extensions`, and in `INSTALLED_APPS` it's written with an underscore: `'django_extensions'`. To have something to try the commands on, there's a `blog` app with an `Author` model and a `Post` model (title, desc, publish date and a ForeignKey to the author), 8 dummy posts, and a home page that shows them, with a `base.html` and my own CSS file from the `static` folder. All the commands, with what each one does, are in [extension_commands.md](Ch106/extension_commands.md).
  - `show_urls` lists every URL of the project with its view and its name (`--format table` shows it as a table)
  - `shell_plus` is like `shell`, but it also imports tools like `Q`, `F`, `Count` and `timezone`, and `--print-sql` prints the SQL of every query
  - `list_model_info --model blog.Post` shows the fields and methods of a model, and `notes` finds the `TODO` and `FIXME` comments in the code
  - some commands write code for me: `admin_generator blog` and `describe_form blog.Post` print an `admin.py` and a form for my models, and `create_command` and `create_template_tags` make the files for my own `manage.py` command and template tags
  - `runscript` runs a Python file from a `scripts` folder, as long as the file has a `run()` function
  - not all of them work straight away: `runserver_plus` also needs Werkzeug, and a few only work with PostgreSQL. Some delete things: `reset_db` deletes the whole database, and `syncdata` deletes the rows that aren't in the file
  - the posts already existed when I added the author, so the ForeignKey has `null=True`. Without it, `makemigrations` asks for a default author for the old posts

### Django Faker (Ch107)

- **Ch107:** Filling the database with fake data using the `Faker` package, so I don't have to type dummy posts by hand. I installed it with `pip install Faker`. It's a normal Python package, so it doesn't go in `INSTALLED_APPS`. There's a `blog` app with a `Post` model (title, desc, publish date) registered in admin, and I made 100 fake posts for it in the Django shell:

  ```python
  from faker import Faker
  from blog.models import Post

  faker = Faker('en_US')
  for i in range(100):
      Post.objects.create(title=faker.sentence(), desc=faker.paragraph())
  ```
  - `Faker('en_US')` makes the data in American English
  - `faker.sentence()` makes each title and `faker.paragraph()` makes each description. There are many more, like `faker.name()` and `faker.email()`
  - the sentences are random words, so they don't mean anything, but they're fine for testing
  - I didn't give a publish date, so every post got the default, which is today's date
  - the home page at `/` shows the number of posts and lists them in a Bootstrap table
  - I added `django-extensions` here too, for `shell_plus`. `shell_plus --ipython` also needs IPython

### Django Debug Toolbar (Ch108)

- **Ch108:** `django-debug-toolbar` adds a side panel to my pages in the browser that shows what happened while each page loaded. To try it on, there's a `blog` app with a `Post` model (title, desc, publish date) registered in admin, 8 dummy posts, and a home page at `/` that shows them in a Bootstrap table. This is how I set up the toolbar:
  - `pip install django-debug-toolbar`
  - add `"debug_toolbar"` to `INSTALLED_APPS`. It's installed with hyphens but written `debug_toolbar` in the code
  - add `"debug_toolbar.middleware.DebugToolbarMiddleware"` near the top of `MIDDLEWARE`
  - add `INTERNAL_IPS = ["127.0.0.1"]`, because the toolbar only shows to the addresses in this list
  - add its URLs in `urls.py`, only when `DEBUG` is on:

    ```python
    if settings.DEBUG:
        urlpatterns += [
            path("__debug__/", include("debug_toolbar.urls")),
        ]
    ```

    The docs now also have a shorter way that does the same: `urlpatterns = [...] + debug_toolbar_urls()`, imported from `debug_toolbar.toolbar`
- What I can see with it:
  - **SQL** shows every query the page ran, how long each one took and which ones were repeated. My home page needs just one query
  - **Templates** shows which templates were used and the data sent to them
  - **Request** shows the view that ran, with the GET, POST, cookie and session data
  - **Time**, **Settings** and **Static files** show how long the page took, the project's settings and the static files
- The toolbar only appears while `DEBUG = True`, on HTML pages that have a closing `</body>` tag

### Django Silk (Ch109)

- **Ch109:** `django-silk` records every request to my site and shows it on its own page at `/silk/`. To try it on, there's a `blog` app with a `Post` model (title, desc, publish date) registered in admin, 8 dummy posts, and a home page at `/` that shows them in a Bootstrap table. This is how I set up Silk:
  - `pip install django-silk`
  - add `'silk'` to `INSTALLED_APPS`. It's installed as `django-silk` but written `silk` in the code
  - add `'silk.middleware.SilkyMiddleware'` to `MIDDLEWARE`. Mine is right after `SecurityMiddleware`, because Silk misses a request if a middleware above it answers without passing the request on
  - add its URL in `urls.py`:

    ```python
    path('silk/', include('silk.urls', namespace='silk')),
    ```
  - run `python manage.py migrate`, because Silk saves its records in the database
- What I can see at `/silk/`:
  - each request with the time it took, the number of queries and the time spent on them
  - clicking a request shows its headers and body, and every SQL query with how long it took and where in the code it came from
  - my home page runs just one query, on the `blog_post` table
- The debug toolbar (Ch108) is a panel on the page I'm looking at. Silk saves the requests, so I can go back to old ones even after restarting the server, and it records JSON responses too
- Silk can also time my own functions with the `@silk_profile()` decorator
- Anyone can open `/silk/` by default, so keep it for development, or turn on `SILKY_AUTHENTICATION` and `SILKY_AUTHORISATION`. `python manage.py silk_clear_request_log` deletes the saved records

### Django Silk in production (Ch110)

- **Ch110:** The same Silk as Ch109, set up the way a real website needs it. There's a `blog` app with a `Post` model registered in admin, 8 dummy posts and a home page at `/`. On top of the Ch109 steps:
  - `DEBUG = False`, with `ALLOWED_HOSTS = ['127.0.0.1', 'localhost']`
  - with `DEBUG` off, `runserver` doesn't serve CSS, so I added WhiteNoise (as in Ch74): its middleware right after `SecurityMiddleware`, `STATIC_ROOT`, and `python manage.py collectstatic`
  - only staff can open `/silk/`: `SILKY_AUTHENTICATION` asks for a login and `SILKY_AUTHORISATION` allows only staff users. `LOGIN_URL = '/admin/login/'` is needed because Django's default `/accounts/login/` doesn't exist here
  - to record less and keep it small: `SILKY_INTERCEPT_PERCENT` (how many requests out of 100 are saved), `SILKY_MAX_RECORDED_REQUESTS` and `SILKY_MAX_RESPONSE_BODY_SIZE` (in bytes)
  - `SILKY_META = True` also records how long Silk itself takes
- **Its own database:** Silk saves to `silk_db.sqlite3`, so the recorded requests don't fill up my app's database
  - `silk_db` is added to `DATABASES`, and a router ([db_router.py](Ch110/Ch110/db_router.py)) sends everything from the `silk` app there, like in Ch104
  - `silk_db.sqlite3` is in `.gitignore`
- **Profiling:** `@silk_profile(name='Home page')` on the `home` view times the function and its queries, and shows them at `/silk/profiling/`. A part of a function can be timed with `with silk_profile(name='...'):`. A profile is only saved when its request is recorded
- To run this chapter, both databases need migrating and the static files need collecting:

  ```bash
  python manage.py migrate
  python manage.py migrate --database=silk_db
  python manage.py collectstatic
  python manage.py createsuperuser
  ```

## Small projects

- **Bistro:** a one-page restaurant website. The home page is built from small component templates (navbar, hero, story, menu, about, contact and footer), styled with Tailwind CSS (built with the Tailwind CLI) and animated on scroll with GSAP and AOS.
- **BookReview:** books and reviews with function-based views, made right after the forms chapters. You can search by title or author, filter by genre and minimum rating, and sort the list. You have to log in to write a review (one review per book), and only staff users can add, edit or delete books. Styled with Tailwind.
- **BookReviewCBV:** the same book idea again, rebuilt with class-based views after Ch77–Ch79. It has a book library with:
  - list, detail, add, edit and delete pages, all class-based views built on `TemplateView` with `get_context_data()` (the delete page asks first, and only a POST really deletes)
  - **filters** on the list: search in the title or author (a `Q` object), genre, minimum rating and sorting. The choices are in the address (`/?genre=technology&min_rating=4`), and unknown values are ignored
  - **cover images**: an `ImageField` with uploads (`MEDIA_ROOT`, `request.FILES`, `enctype="multipart/form-data"`, needs Pillow). Books without a cover show a coloured block with their first letter
  - **messages** ("Book added", "Book deleted") stored in the session and shown as Bootstrap alerts, plus a "Recently viewed" list kept in the session
  - **RedirectView**: `/latest/` and `/random/` send you to a book, and the old `/books/` address redirects (301) to the list
  - a Bootstrap 5 design with star ratings, cards and icons, and Bootstrap classes added to the form fields from `forms.py`
- **underconst:** a "site under construction" switch. Tick a box in admin and every visitor sees the maintenance page (done with middleware), while staff and the admin pages still work. The page shows a message and the date the site will be back, and admin doesn't accept a date that has already passed. A secret link (`/?u=<key>`) lets someone in without logging in. The key comes from a `.env` file (`MAINTENANCE_BYPASS_KEY`).

I also made a separate project with what I learned here: **[Django QR Code Generator](https://github.com/zarishnasir123/Django-QR-Code-Generator)**.

## Mistakes I made (so you don't have to)

- I deleted migration files after migrating, twice. Then Django said "no such column" because the database and the files didn't match anymore. If you change a model, just run `makemigrations` again.
- Many of my errors were indentation. If a method or a `return` is one level out, it isn't inside the class or function anymore.
- With many projects open in VS Code, auto-import sometimes picked a file from another chapter (`from Ch22 import student`). Check where the import comes from before pressing Enter. It also adds imports nobody asked for: Ch62 still has `from weakref import proxy` and Ch70 has `from unittest.mock import Base`. They don't break anything, but they don't belong there.
- In `urls.py`, `name='home'` needs quotes. Without quotes it's the view function, not a name.
- Middleware runs top to bottom on the way in and bottom to top on the way out. If your middleware blocks pages, let `/admin/` through or you can't get back in to turn it off.
- `runserver` serves CSS for you. Uvicorn and Daphne don't, so the admin looks broken until you fix static files (Ch73–Ch74). With `DEBUG = False`, `runserver` doesn't serve it either (Ch110).
- With class-based views, check which class `urls.py` calls. I wrote `get_context_data()` in my own class, but the URL used the generic `TemplateView`, so my values never showed up. The URL has to point to `views.MyClass.as_view()`.
- A comma is easy to forget in `urls.py`: a missing one made Pylance say `"[" was not closed`. Also, options like `extra_context` go inside `as_view(...)`, not inside `path(...)`.
- The plain `View` class has no `get_context_data()`. That method comes with `TemplateView` (or `ContextMixin`), so use one of those when you want it.
- An `ImageField` needs Pillow installed, and deleting a book row doesn't delete its image file. Remove the file yourself in the delete view, and keep the `media` folder out of Git.
- Tailwind IntelliSense told me to change `flex-grow-1` to `grow` in a Bootstrap page. Bootstrap doesn't have `grow`, so I left it. Editor hints are for one framework only.
- In async views, normal ORM calls like `Student.objects.get()` fail. Use `aget()`, `acount()`, `async for`, or `sync_to_async`.
- `form_class` needs the class, not an object: `form_class = ContactForm`. With brackets I got `'ContactForm' object is not callable`, because Django makes the form itself.
- A `TemplateView` used straight in `urls.py` still needs `template_name`. I forgot it on my thank-you page and got "TemplateResponseMixin requires either a definition of 'template_name'".
- When I overrode `get_form()` I forgot `return form` at the end, so the page showed no fields.
- In Ch87 I typed my email into the login box, but Django's login form asks for the username. To log in with the email, the user model has to use it as its `USERNAME_FIELD` (a small authentication backend also works, but I ended up building the user from `AbstractBaseUser`).
- Decide the custom user model before the first `migrate`. In Ch87 I changed it twice. The first time the database had no users, so I just started again. The second time it had users, so I tested the migration on a copy of the database first.
- A decorator I wrote for a function view can't go straight on a method of a class, because the method receives `self` first. Use `@method_decorator(my_decorator, name='dispatch')` on the class (Ch90). Putting it on `dispatch` covers `get()` and `post()` together.
- Django's admin has its own templates in a `registration/` folder too, for example `password_change_form.html`. If my app has a file with the same name, whichever app is listed first in `INSTALLED_APPS` wins, so my `registration` app had to go above `django.contrib.admin` (Ch91). Giving my templates their own folder name, like `myapp/`, avoids the problem (Ch92).
- Async doesn't speed up separate requests. Under Uvicorn, Django already gives every sync request its own thread, so three sync requests at once took the same time as three async ones. Async helps inside one view that has to wait for many things, like the 5 API calls in Ch93.
- If a middleware uses `request.user`, it has to be listed below `AuthenticationMiddleware`. Above it, `request.user` doesn't exist yet and the pages crash (Ch94).
- Two apps with the same url name (like `dashboard`) is not an error, and that's the problem: `{% url 'dashboard' %}` quietly gives you the last one in `urlpatterns` (the seller page), so a customer link would open the seller's page. Add `app_name` to each app's `urls.py` and use `{% url 'customer:dashboard' %}` (Ch95).
- In a view I wrote `def get(self, request, **args, **kwargs)` and Pylance said "Only one `**` parameter allowed". It's `*args, **kwargs`: one star collects the extra values in a tuple, two stars collect the named ones in a dictionary (Ch96).
- `JsonResponse([...])` with a list raises `TypeError` unless you add `safe=False`. Wrapping the list in a dictionary (`{'products': [...]}`) also works (Ch97).
- Keep the trailing slash the same in `urls.py` and in JavaScript. My path was `api/products/` but the script used `/api/products`, so Django had to redirect every request, and a POST can't be redirected. Also, `fetch` with POST, PUT or DELETE needs the csrf token in the `X-CSRFToken` header (Ch98).
- A sum of decimals in SQLite can show extra digits (`43.9900000000000`). Format money with `:.2f` when showing it (Ch99).
- Nothing after a `return` runs. In Ch100 I wrote `return render(...)` above the `books = ...` lines, so the query never ran and the table was empty. `render()` also needs the `request` first, then the template, then the data for it: `render(request, 'myapp/home.html', {'books': books})`.
- `connection.queries` (used to count queries in Ch100) stays empty when `DEBUG = False`, so it only works while developing.
- `ListView` and `get_page()` treat a wrong page number differently. `?page=999` is a 404 in a `ListView` but shows the last page with `get_page()` (Ch101–Ch102). Also, `orphans` has to be smaller than the page size.
- I left a value empty in `settings.py` (`'format' : ,`) and Pylance showed four errors, three of them saying `"{" was not closed`. The braces were fine. One missing value confused the rest, so fix the first strange line before counting brackets (Ch103).
- The `'style'` of a log format has to match how the format is written: `{asctime}` needs `'{'` and `%(asctime)s` needs `'%'`.
- Logging can't create folders. If the log file is in a folder that doesn't exist, the project won't start, so create it in `settings.py` (Ch103).
- With more than one database, a plain `migrate` only creates the tables in `default`. The other databases need `--database=blog_db` and `--database=product_db`, or the page says `no such table: blog_post` (Ch104).
- In the Django shell, the line inside a `for` loop needs 4 spaces too, or it says `IndentationError`. The loop also only runs after pressing Enter on an empty `...` line, so nothing is saved before that (Ch107).
- I pasted the debug toolbar's `urls.py` snippet over my own. The `# Existing URLs` line in it only stands for the URLs you already have, so I lost the `admin/` path and `/admin/` showed "Page not found" (Ch108).
- Silk showed almost nothing in Ch110 because `SILKY_INTERCEPT_PERCENT = 10` records only about 1 request in 10. While testing, set it to 100 (Ch110).
- Pylance said `Import "silk.profiling.profiler" could not be resolved` although the code ran. VS Code was looking at another chapter's `venv`, so select this chapter's interpreter, or add its `site-packages` to `python.analysis.extraPaths` (Ch110).
- In the earlier chapters I pushed `db.sqlite3` too. That was fine here because it only had practice data (dummy students and test users), but in a real project the database holds real users, so I stopped and added it to `.gitignore`. Do the same with `.env` files from day one.

## What's next

That's the end of my Django chapters. I'm keeping this repo as my notes, because I can open any chapter and see how I did something. Next I want to:

- redo BookReviewCBV with the generic class-based views (`ListView`, `DetailView`, `CreateView`, `UpdateView` and `DeleteView`) to use even less code
- learn Django REST Framework
- learn testing
- deploy a project so it's online

If you're learning Django too, feel free to use anything here. Good luck!
