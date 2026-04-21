def car_info(
        manufacturer, model, **kwargs):
    """For storing car info"""
    kwargs['manufacturer'] = manufacturer
    kwargs['model'] = model
    return kwargs

selected_car = car_info(
        'mercedes', 'c-class coupe', color = 'silver',
        interior = 'leather')

print(selected_car)