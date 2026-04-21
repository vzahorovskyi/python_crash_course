def car_info(manufacturer, model, **kwargs):
    """For storing car info"""
    kwargs['manufacturer'] = manufacturer
    kwargs['model'] = model
    return kwargs