from django.urls import path, include

urlpatterns = [
    path('api/sources/', include('sources.urls')),
    path('api/topics/', include('topics.urls')),
    path('api/authors/', include('authors.urls')),
]
