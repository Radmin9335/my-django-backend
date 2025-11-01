from admin_tools.dashboard import Dashboard, AppIndexDashboard
from django.utils.translation import gettext_lazy as _

class CustomIndexDashboard(Dashboard):
    """
    داشبورد اصلی Admin Tools
    """
    def init_with_context(self, context):
        self.children.append(
            # بخش "مدیریت مدارس"
            AppIndexDashboard(title=_('مدارس'), app_list=['management'])
        )
