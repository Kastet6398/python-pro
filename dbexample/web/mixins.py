from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import AccessMixin
from django.http import HttpResponseRedirect


class SoftDeleteMixin:
    def form_valid(self, request, *args, **kwargs):
        self.object = self.get_object()
        self.object.is_deleted = True
        self.object.save()
        return HttpResponseRedirect(self.get_success_url())


class OwnershipOrAdminRequiredMixin(AccessMixin):
    owner_field = "author"

    def dispatch(self, request, *args, **kwargs):
        if not kwargs.get("skip_check", False) and (
            not request.user.is_authenticated
            or (
                getattr(self.get_object(), self.owner_field) != request.user
                and not request.user.is_staff
            )
        ):
            raise PermissionDenied

        return super().dispatch(request, *args, **kwargs)


class AuthorMixin:
    owner_field = "author"

    def form_valid(self, form):
        setattr(form.instance, self.owner_field, self.request.user)
        return super().form_valid(form)


class NotDeletedMixin(OwnershipOrAdminRequiredMixin):
    is_deleted_field = "is_deleted"

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()

        kwargs["skip_check"] = kwargs.get("skip_check", True) and not getattr(
            obj, self.is_deleted_field
        )

        return super().dispatch(request, *args, **kwargs)


class PublishedRequiredMixin(OwnershipOrAdminRequiredMixin):
    is_published_field = "is_published"

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()

        kwargs["skip_check"] = kwargs.get("skip_check", True) and getattr(
            obj, self.is_published_field
        )

        return super().dispatch(request, *args, **kwargs)


class ViewCountMixin:
    view_field = "views"

    def get(self, request, *args, **kwargs):
        obj = self.get_object()
        current_views = getattr(obj, self.view_field, 0) or 0
        setattr(obj, self.view_field, current_views + 1)
        obj.save(update_fields=[self.view_field])
        return super().get(request, *args, **kwargs)


class PublishMixin:
    is_published_field = "is_published"

    def form_valid(self, form):
        setattr(form.instance, self.is_published_field, True)
        return super().form_valid(form)


class StaffRequiredMixin(AccessMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class PublishedRequiredListMixin:
    owner_field = "author"
    is_published_field = "is_published"

    def get_queryset(self):
        qs = super().get_queryset()

        if self.request.user.is_staff:
            return qs

        if not self.request.user.is_authenticated:
            return qs.filter(
                **{
                    self.is_published_field: True,
                }
            )

        others_qs = qs.exclude(**{self.owner_field: self.request.user}).filter(
            **{
                self.is_published_field: True,
            }
        )

        own_qs = qs.filter(**{self.owner_field: self.request.user})
        return own_qs | others_qs


class NotDeletedListMixin:
    owner_field = "author"
    is_deleted_field = "is_deleted"

    def get_queryset(self):
        qs = super().get_queryset()

        if self.request.user.is_staff:
            return qs

        if not self.request.user.is_authenticated:
            return qs.filter(
                **{
                    self.is_deleted_field: False,
                }
            )

        others_qs = qs.exclude(**{self.owner_field: self.request.user}).filter(
            **{
                self.is_deleted_field: False,
            }
        )

        own_qs = qs.filter(**{self.owner_field: self.request.user})

        return own_qs | others_qs
