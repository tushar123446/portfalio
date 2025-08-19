
# Create your views here.
from django.shortcuts import render
from Profile.models import Profile

def main_views(req, *args, **kwargs):
    code = str(kwargs.get("ref_code"))
    try:
        Profile = Profile.objects.get(code=code)
        req.session['ref_profile'] = Profile.id
        print('id',Profile.id)
    except:
        pass
    print(req.session.get_expiry_date())
    return render(req,"editor.html",{})
