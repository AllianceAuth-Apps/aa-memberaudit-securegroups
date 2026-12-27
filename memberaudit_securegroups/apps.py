"""App's base definitions"""

from django.apps import AppConfig


class MemberAuditSecureGroupsConfig(AppConfig):
    """App config for Member Audit Secure Groups."""

    name = "memberaudit_securegroups"
    label = "memberaudit_securegroups"
    verbose_name = "Secure Groups (Member Audit Integration)"
