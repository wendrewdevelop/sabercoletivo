def modulos_ativos_context(request):
    tenant = request.tenant 

    if hasattr(tenant, 'get_modulos_ativos'):
        modulos = tenant.get_modulos_ativos()
    else:
        modulos = {
            'LMS_ATIVO': True, 
            'ERP_ATIVO': True, 
            'BLOG_ATIVO': True
        } 
        
    return {'MODULOS_ATIVOS': modulos}