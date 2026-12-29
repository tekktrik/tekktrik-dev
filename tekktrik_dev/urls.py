# SPDX-FileCopyrightText: 2026 Alec Delaney
# SPDX-License-Identifier: MIT

"""URL configuration for tekktrik_dev project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/

Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))

"""

from datetime import timedelta

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from health_check.views import HealthCheckView

import blog.views
import contributions.views
import core.views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", core.views.index),
    path("about/", core.views.about),
    path("recent/", contributions.views.recent),
    path("other/", blog.views.blog),
    path(
        "health/",
        include(
            [
                path(
                    "application/",
                    HealthCheckView.as_view(
                        checks=[
                            "health_check.Cache",
                            "health_check.Database",
                            "health_check.Mail",
                            "health_check.Storage",
                        ],
                        max_age=timedelta(seconds=30),
                        allow_anonymous=True,
                    ),
                    name="health_check-application",
                ),
            ]
        ),
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
