from django.shortcuts import render, redirect
import random

cat_data = {
    'name': '',
    'age': 1,
    'fullness': 40,
    'happiness': 40,
    'is_sleeping': False,
    'avatar': 'img/neutral.jpg'
}

def cat_start_view(request):
    if request.method == 'POST':
        name = request.POST.get('cat_name', '').strip()
        if name:
            cat_data['name'] = name
            cat_data['fullness'] = 40
            cat_data['happiness'] = 40
            cat_data['is_sleeping'] = False
            cat_data['avatar'] = 'img/neutral.jpg'
            return redirect('/cat_stats/')
    return render(request, 'cat_start.html')

def cat_stats_view(request):
    if not cat_data['name']:
        return redirect('/')

    if request.method == 'POST':
        action = request.POST.get('action')

        match action:
            case 'feed' if not cat_data['is_sleeping']:
                cat_data['fullness'] += 15
                cat_data['happiness'] += 5
                if cat_data['fullness'] > 100:
                    cat_data['happiness'] -= 30

            case 'play':
                if cat_data['is_sleeping']:
                    cat_data['is_sleeping'] = False
                    cat_data['happiness'] -= 5
                else:
                    if random.randint(1, 3) == 1:
                        cat_data['happiness'] = 0
                    else:
                        cat_data['happiness'] += 15
                    cat_data['fullness'] -= 10

            case 'sleep' if not cat_data['is_sleeping']:
                cat_data['is_sleeping'] = True
            case _:
                pass

        if cat_data['fullness'] > 100: cat_data['fullness'] = 100
        if cat_data['fullness'] < 0: cat_data['fullness'] = 0
        if cat_data['happiness'] > 100: cat_data['happiness'] = 100
        if cat_data['happiness'] < 0: cat_data['happiness'] = 0

        if cat_data['is_sleeping']:
            cat_data['avatar'] = 'img/sleeping.jpg'
        elif cat_data['happiness'] < 20 or cat_data['fullness'] < 20:
            cat_data['avatar'] = 'img/sad.jpg'
        elif cat_data['happiness'] > 70 and cat_data['fullness'] > 70:
            cat_data['avatar'] = 'img/happy.jpg'
        else:
            cat_data['avatar'] = 'img/neutral.jpg'

        return redirect('/cat_stats/')

    return render(request, 'cat_stats.html', {'cat': cat_data})