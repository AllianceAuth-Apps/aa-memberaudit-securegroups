<div align="center">

<h1>Member Audit Secure Groups</h1>

[![release](https://img.shields.io/pypi/v/aa-memberaudit-securegroups?label=release)](https://pypi.org/project/aa-memberaudit-securegroups/)
[![python](https://img.shields.io/pypi/pyversions/aa-memberaudit-securegroups)](https://pypi.org/project/aa-memberaudit-securegroups/)
[![alliance auth](https://img.shields.io/badge/alliance_auth-5.x-blue)](https://gitlab.com/allianceauth/allianceauth)
[![CI/CD](https://github.com/AllianceAuth-Apps/aa-memberaudit-securegroups/actions/workflows/ci-cd.yaml/badge.svg)](https://github.com/AllianceAuth-Apps/aa-memberaudit-securegroups/actions/workflows/ci-cd.yaml)
[![codecov](https://codecov.io/github/AllianceAuth-Apps/aa-memberaudit-securegroups/graph/badge.svg?token=SqVuzCAEja)](https://codecov.io/github/AllianceAuth-Apps/aa-memberaudit-securegroups)

Manage your groups with Member Audit.<br>
Built for Alliance Auth.

**[Installation](#installation)** · **[User Guide](#user-guide)** · **[Discord](https://discord.gg/zmh52wnfvM)**

</div>

## Features

Member Audit Secure Groups adds filters to [Secure Groups](https://github.com/Solar-Helix-Independent-Transport/allianceauth-secure-groups), so you can decide who gets into a group based on:

- **Activity**: Users who have recently been online in the game
- **Assets**: Users who own a specific item, e.g. a capital ship
- **Character age**: Users who have a character of a minimum age
- **Compliance**: Users who have registered all their characters with Member Audit, or those who have not
- **Corporation**: Users who have a specific role or title in one of your corporations, or have been in their corporation for a certain time
- **Home station**: Users who have their death clone at a specific station or structure
- **Skills**: Users who have trained one of your skill sets, or have enough skill points

See [Filters](#filters) for how each filter works in detail.

> [!NOTE]
> Member Audit Secure Groups is an app for [Alliance Auth](https://gitlab.com/allianceauth/allianceauth), the popular community platform for managing EVE Online groups. You need a running Alliance Auth installation to use it.

### Related apps

- [Member Audit](https://github.com/AllianceAuth-Apps/aa-memberaudit): Provides the character data for the filters (required)
- [Secure Groups](https://github.com/Solar-Helix-Independent-Transport/allianceauth-secure-groups): Adds and removes the group members based on the filters (required)

## Installation

> [!IMPORTANT]
> Are you still using the abandoned app [aa-ma-securegroups](https://github.com/ppfeufer/aa-ma-securegroups)? This app is its official successor. Please follow [Updating from aa-ma-securegroups](#updating-from-aa-ma-securegroups) instead.

### Step 1 - Check prerequisites

Please make sure you have the following installed and set up before continuing:

- [Alliance Auth](https://gitlab.com/allianceauth/allianceauth) 5
- [Member Audit](https://github.com/AllianceAuth-Apps/aa-memberaudit) 5.5 or newer
- [Secure Groups](https://github.com/Solar-Helix-Independent-Transport/allianceauth-secure-groups) 0.10.1 or newer

### Step 2 - Install app

Make sure you are in the virtual environment (venv) of your Alliance Auth installation. Then install the newest release from PyPI:

```bash
pip install aa-memberaudit-securegroups
```

### Step 3 - Configure settings

Add `'memberaudit_securegroups'` to `INSTALLED_APPS` in your `local.py`.

### Step 4 - Finalize installation

Run migrations:

```bash
python manage.py migrate
```

Restart your supervisor services for Auth.

Congratulations! You are now ready to [set up your first smart group](#setting-up-a-smart-group).

## Updating

```bash
pip install -U aa-memberaudit-securegroups

python manage.py migrate

python manage.py collectstatic --noinput
```

Finally restart your AA supervisor services.

### Updating from aa-ma-securegroups

This app replaces the abandoned app aa-ma-securegroups. Your existing filters and smart groups are kept.

> [!WARNING]
> This app requires Alliance Auth 5, but aa-ma-securegroups only runs on Alliance Auth 4. Please follow the [update instructions for Alliance Auth 5](https://gitlab.com/allianceauth/allianceauth/-/releases/v5.0.0), and replace the package as part of that update. Also check the other [prerequisites](#step-1---check-prerequisites).

Make sure you are in the virtual environment (venv) of your Alliance Auth installation. Then uninstall the old package:

```bash
pip uninstall aa-ma-securegroups
```

Install the new package:

```bash
pip install aa-memberaudit-securegroups
```

Run migrations and copy static files:

```bash
python manage.py migrate

python manage.py collectstatic --noinput
```

Finally restart your AA supervisor services.

## User Guide

### Setting up a smart group

A smart group is an Alliance Auth group that is managed by Secure Groups. You set it up on the admin site:

1. Create a normal Alliance Auth group, or choose an existing one.
2. Create one or more filters under "Secure Groups (Member Audit Integration)". The description you enter is shown to your users.
3. Create a smart group under "Secure Groups", then select your group and your filters.

Users must pass **all** filters of a smart group. If you need other combinations, e.g. passing one of two filters, use the "Smart Filter: Expression" from Secure Groups.

Please see [Secure Groups](https://github.com/Solar-Helix-Independent-Transport/allianceauth-secure-groups) for all other options of smart groups, e.g. adding users automatically or grace periods.

### Example

Let's say you want a group for capital pilots who have been in your corporation for at least 90 days:

1. Create a skill set for capital pilots in Member Audit, unless you already have one.
2. Create a "Smart Filter: Skill Set" and select that skill set.
3. Create a "Smart Filter: Time in Corporation" and set the minimum days to 90.
4. Create a smart group for your capital pilots group and select both filters.

The time in corporation filter works for any corporation. To limit the group to your own members, also restrict the Alliance Auth group to the matching state, e.g. "Member".

### Filters

On the admin site all filter names start with "Smart Filter:".

Name | Passes if ... | Checked characters
-- | -- | --
Activity | A character has logged in or out within the last X days | All
Asset | A character owns at least one of the selected items | All
Character Age | A character is more than X days old | All
Compliance | The user has access to Member Audit and all their characters are registered | All
Corporation Role | A character has the selected role and is in one of the selected corporations. Roles that only apply at the headquarters, a base or other locations don't count. | Main, optionally alts
Corporation Title | A character has the title and is in one of the selected corporations | Main, optionally alts
Home Station (Death Clone) | A character has the selected home station | Main, optionally alts
Skill Points | A character has more than X skill points | All
Skill Set | A character has all required skills of at least one of the selected skill sets | All, mains only or alts only
Time in Corporation | The main character has been in its current corporation for at least X days | Main

Unless stated otherwise, one matching character is enough to pass a filter.

Some filters have additional options:

Option | Filters | Description
-- | -- | --
Character type | Skill Set | Whether to check any character, mains only or alts only. The default is any character.
Include alts | Corporation Role, Corporation Title, Home Station (Death Clone) | Also checks the alts of a user. By default, only the main character is checked.
Reversed logic | Compliance, Time in Corporation | Reverses the filter, so that it passes users who are *not* compliant, or whose main character has been in its current corporation for *less* than X days. Reversed compliance also passes users without access to Member Audit, e.g. guests. To exclude them, restrict the Alliance Auth group to the matching states.

> [!WARNING]
> Don't use a smart group with the compliance filter to give users access to Member Audit. The filter only treats users with access as compliant, so they could be locked out or repeatedly added and removed. Grant access through a state or another group instead.

## Support & Contribution

For bugs and feature requests, please open an [issue](https://github.com/AllianceAuth-Apps/aa-memberaudit-securegroups/issues). For questions, join our [Discord](https://discord.gg/zmh52wnfvM) server.

Contributions are welcome! Please discuss your idea on Discord first.

## Credits

Many thanks to [Rebecca Claire Murphy](https://gitlab.com/rcmurphy) (aka Myrhea) for creating this app.

"EVE", "EVE Online", "CCP", and all related logos and images are trademarks or registered trademarks of CCP hf.
