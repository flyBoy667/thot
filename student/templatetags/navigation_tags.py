from django import template

register = template.Library()


@register.simple_tag(takes_context=True)
def active_class(context, url_name):
    request = context['request']
    return 'active' if url_name in request.resolver_match.url_name  else ''
