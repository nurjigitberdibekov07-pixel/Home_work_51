from django.shortcuts import render , redirect
from cat_app.cat_db import CatDB

def register(request):
    return render(request, 'register.html')

def reg_to_db(request):
        new_cat = {
            'name': request.POST.get('name').strip(),
            'age': 1,
            'satiety': 40,
            'happiness': 40,
            'sleeping': False
        }
        CatDB.cat[0]=(new_cat)
        return redirect('cat_stats')


def cat_stats(request):
      context = {'cat': CatDB.cat, 'cat_image': CatDB.cat_image}
      return render(request, 'cat_stats.html', context)

def play_cat(request):
    CatDB.play()
    return redirect('cat_stats')

def feed_cat(request):
    CatDB.feed()
    return redirect('cat_stats')

def sleeping_cat(request):
    CatDB.sleep()
    return redirect('cat_stats')

def wake_up_cat(request):
    CatDB.wake()
    return redirect('cat_stats')