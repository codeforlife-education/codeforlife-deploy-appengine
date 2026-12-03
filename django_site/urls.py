from django.contrib import admin
from django.urls import include, path, re_path
from game import api_spa_urls, python_den_urls
from game import urls as game_urls
from portal import urls as portal_urls

from django_site.views import versions

js_info_dict = {"packages": ("conf.locale",)}

admin.autodiscover()

urlpatterns = [
    re_path(r"^", include(portal_urls)),
    path("administration/", admin.site.urls),
    re_path(r"^rapidrouter/", include(game_urls)),
    re_path(r"^pythonden/", include(python_den_urls)),
    # The new Rapid Router frontend's API. Outside the dispatched prefixes, so
    # requests come straight here rather than through the frontend's service.
    path("api/rapidrouter/", include(api_spa_urls)),
    re_path(r"^versions/$", versions, name="versions"),
]
