
from datetime import datetime

def site_defaults(request):
    return {
        "SITE_NAME": "Motor Elite",
        "YEAR": datetime.now().year,
    }
