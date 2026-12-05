"""مولّد تلقائياً — مكتبة cybrid_api_id_python لـ APL.

مكتبة cybrid_api_id للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cybrid_api_id، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CYBRID_API_ID_PYTHON_FUNCS = {
    "سيبريد_ابي_يد_ابي_بانك_ابليكاتيونس_يدب_ابي_بانك_ابليكاتيونس_يدب_ابي": "cybrid_api_id.api.bank_applications_idp_api.BankApplicationsIdpApi",
    "سيبريد_ابي_يد_ابي_بانك_ابليكاتيونس_يدب_ابي_بانك_ابليكاتيونس_يدب_ابي_إنشاء_بانك_ابليكاتيون": "cybrid_api_id.api.bank_applications_idp_api.BankApplicationsIdpApi.create_bank_application",
    "سيبريد_ابي_يد_ابي_بانك_ابليكاتيونس_يدب_ابي_بانك_ابليكاتيونس_يدب_ابي_احذف_بانك_ابليكاتيون": "cybrid_api_id.api.bank_applications_idp_api.BankApplicationsIdpApi.delete_bank_application",
    "سيبريد_ابي_يد_ابي_بانك_ابليكاتيونس_يدب_ابي_بانك_ابليكاتيونس_يدب_ابي_جلب_بانك_ابليكاتيون": "cybrid_api_id.api.bank_applications_idp_api.BankApplicationsIdpApi.get_bank_application",
    "سيبريد_ابي_يد_ابي_بانك_ابليكاتيونس_يدب_ابي_بانك_ابليكاتيونس_يدب_ابي_حدّث_بانك_ابليكاتيون": "cybrid_api_id.api.bank_applications_idp_api.BankApplicationsIdpApi.update_bank_application",
    "سيبريد_ابي_يد_ابي_بانك_ابليكاتيونس_يدب_ابي_بانك_ابليكاتيونس_يدب_ابي_قائمة_بانك_ابليكاتيونس": "cybrid_api_id.api.bank_applications_idp_api.BankApplicationsIdpApi.list_bank_applications",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت": "cybrid_api_id.api_client.ApiClient",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_أغلق": "cybrid_api_id.api_client.ApiClient.close",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_استدعاء_ابي": "cybrid_api_id.api_client.ApiClient.call_api",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_باراميتيرس_إلى_توبليس": "cybrid_api_id.api_client.ApiClient.parameters_to_tuples",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_باراميتيرس_إلى_مولتيبارت": "cybrid_api_id.api_client.ApiClient.parameters_to_multipart",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_جلب_ملف_بيانات_اند_أغلق_ملف": "cybrid_api_id.api_client.ApiClient.get_file_data_and_close_file",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_حدّث_بارامس_فور_اوث": "cybrid_api_id.api_client.ApiClient.update_params_for_auth",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_ديسيرياليز": "cybrid_api_id.api_client.ApiClient.deserialize",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_ريكويست": "cybrid_api_id.api_client.ApiClient.request",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_سانيتيز_فور_سيرياليزاتيون": "cybrid_api_id.api_client.ApiClient.sanitize_for_serialization",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_اكسيبت": "cybrid_api_id.api_client.ApiClient.select_header_accept",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_كونتينت_نوع": "cybrid_api_id.api_client.ApiClient.select_header_content_type",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_ضبط_افتراضي_هيدير": "cybrid_api_id.api_client.ApiClient.set_default_header",
    "سيبريد_ابي_يد_ابي_كلينت_ابي_كلينت_فيليس_باراميتيرس": "cybrid_api_id.api_client.ApiClient.files_parameters",
    "سيبريد_ابي_يد_ابي_كلينت_يندبوينت": "cybrid_api_id.api_client.Endpoint",
    "سيبريد_ابي_يد_ابي_كلينت_يندبوينت_استدعاء_ويث_هتب_معلومات": "cybrid_api_id.api_client.Endpoint.call_with_http_info",
    "سيبريد_ابي_يد_ابي_كوستومير_توكينس_يدب_ابي_كوستومير_توكينس_يدب_ابي": "cybrid_api_id.api.customer_tokens_idp_api.CustomerTokensIdpApi",
    "سيبريد_ابي_يد_ابي_كوستومير_توكينس_يدب_ابي_كوستومير_توكينس_يدب_ابي_إنشاء_كوستومير_توكين": "cybrid_api_id.api.customer_tokens_idp_api.CustomerTokensIdpApi.create_customer_token",
    "سيبريد_ابي_يد_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي": "cybrid_api_id.api.organization_applications_idp_api.OrganizationApplicationsIdpApi",
    "سيبريد_ابي_يد_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_إنشاء_ورجانيزاتيون_ابليكاتيون": "cybrid_api_id.api.organization_applications_idp_api.OrganizationApplicationsIdpApi.create_organization_application",
    "سيبريد_ابي_يد_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_احذف_ورجانيزاتيون_ابليكاتيون": "cybrid_api_id.api.organization_applications_idp_api.OrganizationApplicationsIdpApi.delete_organization_application",
    "سيبريد_ابي_يد_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_جلب_ورجانيزاتيون_ابليكاتيون": "cybrid_api_id.api.organization_applications_idp_api.OrganizationApplicationsIdpApi.get_organization_application",
    "سيبريد_ابي_يد_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_حدّث_ورجانيزاتيون_ابليكاتيون": "cybrid_api_id.api.organization_applications_idp_api.OrganizationApplicationsIdpApi.update_organization_application",
    "سيبريد_ابي_يد_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_ورجانيزاتيون_ابليكاتيونس_يدب_ابي_قائمة_ورجانيزاتيون_ابليكاتيونس": "cybrid_api_id.api.organization_applications_idp_api.OrganizationApplicationsIdpApi.list_organization_applications",
    "سيبريد_ابي_يد_ابي_وسيرس_يدب_ابي_وسيرس_يدب_ابي": "cybrid_api_id.api.users_idp_api.UsersIdpApi",
    "سيبريد_ابي_يد_ابي_وسيرس_يدب_ابي_وسيرس_يدب_ابي_إنشاء_وسير": "cybrid_api_id.api.users_idp_api.UsersIdpApi.create_user",
    "سيبريد_ابي_يد_ابي_وسيرس_يدب_ابي_وسيرس_يدب_ابي_جلب_وسير": "cybrid_api_id.api.users_idp_api.UsersIdpApi.get_user",
    "سيبريد_ابي_يد_ابي_وسيرس_يدب_ابي_وسيرس_يدب_ابي_حدّث_وسير": "cybrid_api_id.api.users_idp_api.UsersIdpApi.update_user",
    "سيبريد_ابي_يد_ابي_وسيرس_يدب_ابي_وسيرس_يدب_ابي_ديسابل_وسير": "cybrid_api_id.api.users_idp_api.UsersIdpApi.disable_user",
    "سيبريد_ابي_يد_ابي_وسيرس_يدب_ابي_وسيرس_يدب_ابي_قائمة_وسير": "cybrid_api_id.api.users_idp_api.UsersIdpApi.list_user",
    "سيبريد_ابي_يد_ريست_REST_ريسبونس": "cybrid_api_id.rest.RESTResponse",
    "سيبريد_ابي_يد_ريست_REST_ريسبونس_جيثيدير": "cybrid_api_id.rest.RESTResponse.getheader",
    "سيبريد_ابي_يد_ريست_REST_ريسبونس_جيثيديرس": "cybrid_api_id.rest.RESTResponse.getheaders",
    "سيبريد_ابي_يد_ريست_REST_كلينت_وبجيكت": "cybrid_api_id.rest.RESTClientObject",
    "سيبريد_ابي_يد_ريست_REST_كلينت_وبجيكت_GET": "cybrid_api_id.rest.RESTClientObject.GET",
    "سيبريد_ابي_يد_ريست_REST_كلينت_وبجيكت_HEAD": "cybrid_api_id.rest.RESTClientObject.HEAD",
    "سيبريد_ابي_يد_ريست_REST_كلينت_وبجيكت_PATCH": "cybrid_api_id.rest.RESTClientObject.PATCH",
    "سيبريد_ابي_يد_ريست_REST_كلينت_وبجيكت_POST": "cybrid_api_id.rest.RESTClientObject.POST",
    "سيبريد_ابي_يد_ريست_REST_كلينت_وبجيكت_PUT": "cybrid_api_id.rest.RESTClientObject.PUT",
    "سيبريد_ابي_يد_ريست_REST_كلينت_وبجيكت_احذف": "cybrid_api_id.rest.RESTClientObject.DELETE",
    "سيبريد_ابي_يد_ريست_REST_كلينت_وبجيكت_خيارات": "cybrid_api_id.rest.RESTClientObject.OPTIONS",
    "سيبريد_ابي_يد_ريست_REST_كلينت_وبجيكت_ريكويست": "cybrid_api_id.rest.RESTClientObject.request",
    "سيبريد_ابي_يد_ريست_شاولد_بيباس_بروكسيس": "cybrid_api_id.rest.should_bypass_proxies",
    "سيبريد_ابي_يد_ريست_هل_يبف_4": "cybrid_api_id.rest.is_ipv4",
    "سيبريد_ابي_يد_ريست_ين_يبف_4_نيت": "cybrid_api_id.rest.in_ipv4net",
    "سيبريد_ابي_يد_كونفيجوراتيون_كونفيجوراتيون": "cybrid_api_id.configuration.Configuration",
    "سيبريد_ابي_يد_كونفيجوراتيون_كونفيجوراتيون_إلى_ديبوج_ريبورت": "cybrid_api_id.configuration.Configuration.to_debug_report",
    "سيبريد_ابي_يد_كونفيجوراتيون_كونفيجوراتيون_اوث_سيتينجس": "cybrid_api_id.configuration.Configuration.auth_settings",
    "سيبريد_ابي_يد_كونفيجوراتيون_كونفيجوراتيون_جلب_ابي_مفتاح_ويث_بريفيكس": "cybrid_api_id.configuration.Configuration.get_api_key_with_prefix",
    "سيبريد_ابي_يد_كونفيجوراتيون_كونفيجوراتيون_جلب_افتراضي_انسخ": "cybrid_api_id.configuration.Configuration.get_default_copy",
    "سيبريد_ابي_يد_كونفيجوراتيون_كونفيجوراتيون_جلب_باسيك_اوث_توكين": "cybrid_api_id.configuration.Configuration.get_basic_auth_token",
    "سيبريد_ابي_يد_كونفيجوراتيون_كونفيجوراتيون_جلب_هوست_سيتينجس": "cybrid_api_id.configuration.Configuration.get_host_settings",
    "سيبريد_ابي_يد_كونفيجوراتيون_كونفيجوراتيون_جلب_هوست_فروم_سيتينجس": "cybrid_api_id.configuration.Configuration.get_host_from_settings",
    "سيبريد_ابي_يد_كونفيجوراتيون_كونفيجوراتيون_ضبط_افتراضي": "cybrid_api_id.configuration.Configuration.set_default",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ابليكاتيون": "cybrid_api_id.model.application.Application",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ابليكاتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.application.Application.additional_properties_type",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ابليكاتيون_ديسكريميناتور": "cybrid_api_id.model.application.Application.discriminator",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ابليكاتيون_وبينابي_أنواع": "cybrid_api_id.model.application.Application.openapi_types",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_قائمة_ابليكاتيون_قائمة": "cybrid_api_id.model.application_list.ApplicationList",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_قائمة_ابليكاتيون_قائمة_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.application_list.ApplicationList.additional_properties_type",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_قائمة_ابليكاتيون_قائمة_ديسكريميناتور": "cybrid_api_id.model.application_list.ApplicationList.discriminator",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_قائمة_ابليكاتيون_قائمة_وبينابي_أنواع": "cybrid_api_id.model.application_list.ApplicationList.openapi_types",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_قائمة_كسول_يمبورت": "cybrid_api_id.model.application_list.lazy_import",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ويث_سيكريت_ابليكاتيون_ويث_سيكريت": "cybrid_api_id.model.application_with_secret.ApplicationWithSecret",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ويث_سيكريت_ابليكاتيون_ويث_سيكريت_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.application_with_secret.ApplicationWithSecret.additional_properties_type",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ويث_سيكريت_ابليكاتيون_ويث_سيكريت_ديسكريميناتور": "cybrid_api_id.model.application_with_secret.ApplicationWithSecret.discriminator",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ويث_سيكريت_ابليكاتيون_ويث_سيكريت_وبينابي_أنواع": "cybrid_api_id.model.application_with_secret.ApplicationWithSecret.openapi_types",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ويث_سيكريت_كسول_يمبورت": "cybrid_api_id.model.application_with_secret.lazy_import",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ويث_سيكريت_كل_من_ابليكاتيون_ويث_سيكريت_كل_من": "cybrid_api_id.model.application_with_secret_all_of.ApplicationWithSecretAllOf",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ويث_سيكريت_كل_من_ابليكاتيون_ويث_سيكريت_كل_من_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.application_with_secret_all_of.ApplicationWithSecretAllOf.additional_properties_type",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ويث_سيكريت_كل_من_ابليكاتيون_ويث_سيكريت_كل_من_ديسكريميناتور": "cybrid_api_id.model.application_with_secret_all_of.ApplicationWithSecretAllOf.discriminator",
    "سيبريد_ابي_يد_موديل_ابليكاتيون_ويث_سيكريت_كل_من_ابليكاتيون_ويث_سيكريت_كل_من_وبينابي_أنواع": "cybrid_api_id.model.application_with_secret_all_of.ApplicationWithSecretAllOf.openapi_types",
    "سيبريد_ابي_يد_موديل_اكسيس_توكين_اكسيس_توكين": "cybrid_api_id.model.access_token.AccessToken",
    "سيبريد_ابي_يد_موديل_اكسيس_توكين_اكسيس_توكين_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.access_token.AccessToken.additional_properties_type",
    "سيبريد_ابي_يد_موديل_اكسيس_توكين_اكسيس_توكين_ديسكريميناتور": "cybrid_api_id.model.access_token.AccessToken.discriminator",
    "سيبريد_ابي_يد_موديل_اكسيس_توكين_اكسيس_توكين_وبينابي_أنواع": "cybrid_api_id.model.access_token.AccessToken.openapi_types",
    "سيبريد_ابي_يد_موديل_اكسيس_توكين_قائمة_اكسيس_توكين_قائمة": "cybrid_api_id.model.access_token_list.AccessTokenList",
    "سيبريد_ابي_يد_موديل_اكسيس_توكين_قائمة_اكسيس_توكين_قائمة_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.access_token_list.AccessTokenList.additional_properties_type",
    "سيبريد_ابي_يد_موديل_اكسيس_توكين_قائمة_اكسيس_توكين_قائمة_ديسكريميناتور": "cybrid_api_id.model.access_token_list.AccessTokenList.discriminator",
    "سيبريد_ابي_يد_موديل_اكسيس_توكين_قائمة_اكسيس_توكين_قائمة_وبينابي_أنواع": "cybrid_api_id.model.access_token_list.AccessTokenList.openapi_types",
    "سيبريد_ابي_يد_موديل_اكسيس_توكين_قائمة_كسول_يمبورت": "cybrid_api_id.model.access_token_list.lazy_import",
    "سيبريد_ابي_يد_موديل_اوثوريزاتيون_اوثوريزاتيون": "cybrid_api_id.model.authorization.Authorization",
    "سيبريد_ابي_يد_موديل_اوثوريزاتيون_اوثوريزاتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.authorization.Authorization.additional_properties_type",
    "سيبريد_ابي_يد_موديل_اوثوريزاتيون_اوثوريزاتيون_ديسكريميناتور": "cybrid_api_id.model.authorization.Authorization.discriminator",
    "سيبريد_ابي_يد_موديل_اوثوريزاتيون_اوثوريزاتيون_وبينابي_أنواع": "cybrid_api_id.model.authorization.Authorization.openapi_types",
    "سيبريد_ابي_يد_موديل_اوثوريزاتيون_قائمة_اوثوريزاتيون_قائمة": "cybrid_api_id.model.authorization_list.AuthorizationList",
    "سيبريد_ابي_يد_موديل_اوثوريزاتيون_قائمة_اوثوريزاتيون_قائمة_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.authorization_list.AuthorizationList.additional_properties_type",
    "سيبريد_ابي_يد_موديل_اوثوريزاتيون_قائمة_اوثوريزاتيون_قائمة_ديسكريميناتور": "cybrid_api_id.model.authorization_list.AuthorizationList.discriminator",
    "سيبريد_ابي_يد_موديل_اوثوريزاتيون_قائمة_اوثوريزاتيون_قائمة_وبينابي_أنواع": "cybrid_api_id.model.authorization_list.AuthorizationList.openapi_types",
    "سيبريد_ابي_يد_موديل_اوثوريزاتيون_قائمة_كسول_يمبورت": "cybrid_api_id.model.authorization_list.lazy_import",
    "سيبريد_ابي_يد_موديل_باتش_ابليكاتيون_باتش_ابليكاتيون": "cybrid_api_id.model.patch_application.PatchApplication",
    "سيبريد_ابي_يد_موديل_باتش_ابليكاتيون_باتش_ابليكاتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.patch_application.PatchApplication.additional_properties_type",
    "سيبريد_ابي_يد_موديل_باتش_ابليكاتيون_باتش_ابليكاتيون_ديسكريميناتور": "cybrid_api_id.model.patch_application.PatchApplication.discriminator",
    "سيبريد_ابي_يد_موديل_باتش_ابليكاتيون_باتش_ابليكاتيون_وبينابي_أنواع": "cybrid_api_id.model.patch_application.PatchApplication.openapi_types",
    "سيبريد_ابي_يد_موديل_باتش_اوثوريزاتيون_باتش_اوثوريزاتيون": "cybrid_api_id.model.patch_authorization.PatchAuthorization",
    "سيبريد_ابي_يد_موديل_باتش_اوثوريزاتيون_باتش_اوثوريزاتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.patch_authorization.PatchAuthorization.additional_properties_type",
    "سيبريد_ابي_يد_موديل_باتش_اوثوريزاتيون_باتش_اوثوريزاتيون_ديسكريميناتور": "cybrid_api_id.model.patch_authorization.PatchAuthorization.discriminator",
    "سيبريد_ابي_يد_موديل_باتش_اوثوريزاتيون_باتش_اوثوريزاتيون_وبينابي_أنواع": "cybrid_api_id.model.patch_authorization.PatchAuthorization.openapi_types",
    "سيبريد_ابي_يد_موديل_باتش_وسير_باتش_وسير": "cybrid_api_id.model.patch_user.PatchUser",
    "سيبريد_ابي_يد_موديل_باتش_وسير_باتش_وسير_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.patch_user.PatchUser.additional_properties_type",
    "سيبريد_ابي_يد_موديل_باتش_وسير_باتش_وسير_ديسكريميناتور": "cybrid_api_id.model.patch_user.PatchUser.discriminator",
    "سيبريد_ابي_يد_موديل_باتش_وسير_باتش_وسير_وبينابي_أنواع": "cybrid_api_id.model.patch_user.PatchUser.openapi_types",
    "سيبريد_ابي_يد_موديل_بوست_بانك_ابليكاتيون_بوست_بانك_ابليكاتيون": "cybrid_api_id.model.post_bank_application.PostBankApplication",
    "سيبريد_ابي_يد_موديل_بوست_بانك_ابليكاتيون_بوست_بانك_ابليكاتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.post_bank_application.PostBankApplication.additional_properties_type",
    "سيبريد_ابي_يد_موديل_بوست_بانك_ابليكاتيون_بوست_بانك_ابليكاتيون_ديسكريميناتور": "cybrid_api_id.model.post_bank_application.PostBankApplication.discriminator",
    "سيبريد_ابي_يد_موديل_بوست_بانك_ابليكاتيون_بوست_بانك_ابليكاتيون_وبينابي_أنواع": "cybrid_api_id.model.post_bank_application.PostBankApplication.openapi_types",
    "سيبريد_ابي_يد_موديل_بوست_ثروتل_تير_بوست_ثروتل_تير": "cybrid_api_id.model.post_throttle_tier.PostThrottleTier",
    "سيبريد_ابي_يد_موديل_بوست_ثروتل_تير_بوست_ثروتل_تير_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.post_throttle_tier.PostThrottleTier.additional_properties_type",
    "سيبريد_ابي_يد_موديل_بوست_ثروتل_تير_بوست_ثروتل_تير_ديسكريميناتور": "cybrid_api_id.model.post_throttle_tier.PostThrottleTier.discriminator",
    "سيبريد_ابي_يد_موديل_بوست_ثروتل_تير_بوست_ثروتل_تير_وبينابي_أنواع": "cybrid_api_id.model.post_throttle_tier.PostThrottleTier.openapi_types",
    "سيبريد_ابي_يد_موديل_بوست_كوستومير_توكين_بوست_كوستومير_توكين": "cybrid_api_id.model.post_customer_token.PostCustomerToken",
    "سيبريد_ابي_يد_موديل_بوست_كوستومير_توكين_بوست_كوستومير_توكين_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.post_customer_token.PostCustomerToken.additional_properties_type",
    "سيبريد_ابي_يد_موديل_بوست_كوستومير_توكين_بوست_كوستومير_توكين_ديسكريميناتور": "cybrid_api_id.model.post_customer_token.PostCustomerToken.discriminator",
    "سيبريد_ابي_يد_موديل_بوست_كوستومير_توكين_بوست_كوستومير_توكين_وبينابي_أنواع": "cybrid_api_id.model.post_customer_token.PostCustomerToken.openapi_types",
    "سيبريد_ابي_يد_موديل_بوست_ورجانيزاتيون_ابليكاتيون_بوست_ورجانيزاتيون_ابليكاتيون": "cybrid_api_id.model.post_organization_application.PostOrganizationApplication",
    "سيبريد_ابي_يد_موديل_بوست_ورجانيزاتيون_ابليكاتيون_بوست_ورجانيزاتيون_ابليكاتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.post_organization_application.PostOrganizationApplication.additional_properties_type",
    "سيبريد_ابي_يد_موديل_بوست_ورجانيزاتيون_ابليكاتيون_بوست_ورجانيزاتيون_ابليكاتيون_ديسكريميناتور": "cybrid_api_id.model.post_organization_application.PostOrganizationApplication.discriminator",
    "سيبريد_ابي_يد_موديل_بوست_ورجانيزاتيون_ابليكاتيون_بوست_ورجانيزاتيون_ابليكاتيون_وبينابي_أنواع": "cybrid_api_id.model.post_organization_application.PostOrganizationApplication.openapi_types",
    "سيبريد_ابي_يد_موديل_بوست_وسير_بوست_وسير": "cybrid_api_id.model.post_user.PostUser",
    "سيبريد_ابي_يد_موديل_بوست_وسير_بوست_وسير_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.post_user.PostUser.additional_properties_type",
    "سيبريد_ابي_يد_موديل_بوست_وسير_بوست_وسير_ديسكريميناتور": "cybrid_api_id.model.post_user.PostUser.discriminator",
    "سيبريد_ابي_يد_موديل_بوست_وسير_بوست_وسير_وبينابي_أنواع": "cybrid_api_id.model.post_user.PostUser.openapi_types",
    "سيبريد_ابي_يد_موديل_ثروتل_تير_ثروتل_تير": "cybrid_api_id.model.throttle_tier.ThrottleTier",
    "سيبريد_ابي_يد_موديل_ثروتل_تير_ثروتل_تير_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.throttle_tier.ThrottleTier.additional_properties_type",
    "سيبريد_ابي_يد_موديل_ثروتل_تير_ثروتل_تير_ديسكريميناتور": "cybrid_api_id.model.throttle_tier.ThrottleTier.discriminator",
    "سيبريد_ابي_يد_موديل_ثروتل_تير_ثروتل_تير_وبينابي_أنواع": "cybrid_api_id.model.throttle_tier.ThrottleTier.openapi_types",
    "سيبريد_ابي_يد_موديل_خطأ_ريسبونس_خطأ_ريسبونس": "cybrid_api_id.model.error_response.ErrorResponse",
    "سيبريد_ابي_يد_موديل_خطأ_ريسبونس_خطأ_ريسبونس_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.error_response.ErrorResponse.additional_properties_type",
    "سيبريد_ابي_يد_موديل_خطأ_ريسبونس_خطأ_ريسبونس_ديسكريميناتور": "cybrid_api_id.model.error_response.ErrorResponse.discriminator",
    "سيبريد_ابي_يد_موديل_خطأ_ريسبونس_خطأ_ريسبونس_وبينابي_أنواع": "cybrid_api_id.model.error_response.ErrorResponse.openapi_types",
    "سيبريد_ابي_يد_موديل_قائمة_ريكويست_باج_قائمة_ريكويست_باج": "cybrid_api_id.model.list_request_page.ListRequestPage",
    "سيبريد_ابي_يد_موديل_قائمة_ريكويست_باج_قائمة_ريكويست_باج_ديسكريميناتور": "cybrid_api_id.model.list_request_page.ListRequestPage.discriminator",
    "سيبريد_ابي_يد_موديل_قائمة_ريكويست_باج_قائمة_ريكويست_باج_وبينابي_أنواع": "cybrid_api_id.model.list_request_page.ListRequestPage.openapi_types",
    "سيبريد_ابي_يد_موديل_قائمة_ريكويست_بير_باج_قائمة_ريكويست_بير_باج": "cybrid_api_id.model.list_request_per_page.ListRequestPerPage",
    "سيبريد_ابي_يد_موديل_قائمة_ريكويست_بير_باج_قائمة_ريكويست_بير_باج_ديسكريميناتور": "cybrid_api_id.model.list_request_per_page.ListRequestPerPage.discriminator",
    "سيبريد_ابي_يد_موديل_قائمة_ريكويست_بير_باج_قائمة_ريكويست_بير_باج_وبينابي_أنواع": "cybrid_api_id.model.list_request_per_page.ListRequestPerPage.openapi_types",
    "سيبريد_ابي_يد_موديل_كوستومير_توكين_كوستومير_توكين": "cybrid_api_id.model.customer_token.CustomerToken",
    "سيبريد_ابي_يد_موديل_كوستومير_توكين_كوستومير_توكين_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.customer_token.CustomerToken.additional_properties_type",
    "سيبريد_ابي_يد_موديل_كوستومير_توكين_كوستومير_توكين_ديسكريميناتور": "cybrid_api_id.model.customer_token.CustomerToken.discriminator",
    "سيبريد_ابي_يد_موديل_كوستومير_توكين_كوستومير_توكين_وبينابي_أنواع": "cybrid_api_id.model.customer_token.CustomerToken.openapi_types",
    "سيبريد_ابي_يد_موديل_وتيلس_احذف_ونكويرسيبل": "cybrid_api_id.model_utils.remove_uncoercible",
    "سيبريد_ابي_يد_موديل_وتيلس_افتح_ابي_موديل": "cybrid_api_id.model_utils.OpenApiModel",
    "سيبريد_ابي_يد_موديل_وتيلس_افتح_ابي_موديل_ضبط_اتريبوت": "cybrid_api_id.model_utils.OpenApiModel.set_attribute",
    "سيبريد_ابي_يد_موديل_وتيلس_الوس_سينجل_قيمة_ينبوت": "cybrid_api_id.model_utils.allows_single_value_input",
    "سيبريد_ابي_يد_موديل_وتيلس_تشانج_مفاتيح_جس_إلى_بيثون": "cybrid_api_id.model_utils.change_keys_js_to_python",
    "سيبريد_ابي_يد_موديل_وتيلس_تشيك_الويد_قيم": "cybrid_api_id.model_utils.check_allowed_values",
    "سيبريد_ابي_يد_موديل_وتيلس_تشيك_فاليداتيونس": "cybrid_api_id.model_utils.check_validations",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_الوف_ينستانسيس": "cybrid_api_id.model_utils.get_allof_instances",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_انيوف_ينستانسيس": "cybrid_api_id.model_utils.get_anyof_instances",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_بوسيبل_كلاسيس": "cybrid_api_id.model_utils.get_possible_classes",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_ديسكارديد_ارجس": "cybrid_api_id.model_utils.get_discarded_args",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_ديسكريميناتور_كلاس": "cybrid_api_id.model_utils.get_discriminator_class",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_ديسكريميناتيد_كلاسيس": "cybrid_api_id.model_utils.get_discriminated_classes",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_ريكويريد_نوع_كلاسيس": "cybrid_api_id.model_utils.get_required_type_classes",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_سيمبل_كلاس": "cybrid_api_id.model_utils.get_simple_class",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_فاليد_كلاسيس_فراس": "cybrid_api_id.model_utils.get_valid_classes_phrase",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_نوع_خطأ": "cybrid_api_id.model_utils.get_type_error",
    "سيبريد_ابي_يد_موديل_وتيلس_جلب_ونيوف_ينستانك": "cybrid_api_id.model_utils.get_oneof_instance",
    "سيبريد_ابي_يد_موديل_وتيلس_ديسيرياليز_بريميتيف": "cybrid_api_id.model_utils.deserialize_primitive",
    "سيبريد_ابي_يد_موديل_وتيلس_ديسيرياليز_ملف": "cybrid_api_id.model_utils.deserialize_file",
    "سيبريد_ابي_يد_موديل_وتيلس_ديسيرياليز_موديل": "cybrid_api_id.model_utils.deserialize_model",
    "سيبريد_ابي_يد_موديل_وتيلس_فاليدات_اند_كونفيرت_أنواع": "cybrid_api_id.model_utils.validate_and_convert_types",
    "سيبريد_ابي_يد_موديل_وتيلس_فاليدات_جلب_كومبوسيد_معلومات": "cybrid_api_id.model_utils.validate_get_composed_info",
    "سيبريد_ابي_يد_موديل_وتيلس_كومبوسيد_موديل_ينبوت_كلاسيس": "cybrid_api_id.model_utils.composed_model_input_classes",
    "سيبريد_ابي_يد_موديل_وتيلس_كونفيرت_جس_ارجس_إلى_بيثون_ارجس": "cybrid_api_id.model_utils.convert_js_args_to_python_args",
    "سيبريد_ابي_يد_موديل_وتيلس_محاولة_كونفيرت_عنصر": "cybrid_api_id.model_utils.attempt_convert_item",
    "سيبريد_ابي_يد_موديل_وتيلس_مخزّن_بروبيرتي": "cybrid_api_id.model_utils.cached_property",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_إلى_قاموس": "cybrid_api_id.model_utils.model_to_dict",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_سيمبل": "cybrid_api_id.model_utils.ModelSimple",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_سيمبل_إلى_نص": "cybrid_api_id.model_utils.ModelSimple.to_str",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_سيمبل_جلب": "cybrid_api_id.model_utils.ModelSimple.get",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_كومبوسيد": "cybrid_api_id.model_utils.ModelComposed",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_كومبوسيد_إلى_قاموس": "cybrid_api_id.model_utils.ModelComposed.to_dict",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_كومبوسيد_إلى_نص": "cybrid_api_id.model_utils.ModelComposed.to_str",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_كومبوسيد_جلب": "cybrid_api_id.model_utils.ModelComposed.get",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_نورمال": "cybrid_api_id.model_utils.ModelNormal",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_نورمال_إلى_قاموس": "cybrid_api_id.model_utils.ModelNormal.to_dict",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_نورمال_إلى_نص": "cybrid_api_id.model_utils.ModelNormal.to_str",
    "سيبريد_ابي_يد_موديل_وتيلس_موديل_نورمال_جلب": "cybrid_api_id.model_utils.ModelNormal.get",
    "سيبريد_ابي_يد_موديل_وتيلس_نوع_خطأ_ميساج": "cybrid_api_id.model_utils.type_error_message",
    "سيبريد_ابي_يد_موديل_وتيلس_هل_جسون_فاليداتيون_ينابليد": "cybrid_api_id.model_utils.is_json_validation_enabled",
    "سيبريد_ابي_يد_موديل_وتيلس_هل_فاليد_نوع": "cybrid_api_id.model_utils.is_valid_type",
    "سيبريد_ابي_يد_موديل_وتيلس_هل_نوع_نولابل": "cybrid_api_id.model_utils.is_type_nullable",
    "سيبريد_ابي_يد_موديل_وتيلس_وردير_ريسبونس_أنواع": "cybrid_api_id.model_utils.order_response_types",
    "سيبريد_ابي_يد_موديل_وسير_قائمة_كسول_يمبورت": "cybrid_api_id.model.user_list.lazy_import",
    "سيبريد_ابي_يد_موديل_وسير_قائمة_وسير_قائمة": "cybrid_api_id.model.user_list.UserList",
    "سيبريد_ابي_يد_موديل_وسير_قائمة_وسير_قائمة_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.user_list.UserList.additional_properties_type",
    "سيبريد_ابي_يد_موديل_وسير_قائمة_وسير_قائمة_ديسكريميناتور": "cybrid_api_id.model.user_list.UserList.discriminator",
    "سيبريد_ابي_يد_موديل_وسير_قائمة_وسير_قائمة_وبينابي_أنواع": "cybrid_api_id.model.user_list.UserList.openapi_types",
    "سيبريد_ابي_يد_موديل_وسير_وسير": "cybrid_api_id.model.user.User",
    "سيبريد_ابي_يد_موديل_وسير_وسير_اديتيونال_بروبيرتيس_نوع": "cybrid_api_id.model.user.User.additional_properties_type",
    "سيبريد_ابي_يد_موديل_وسير_وسير_ديسكريميناتور": "cybrid_api_id.model.user.User.discriminator",
    "سيبريد_ابي_يد_موديل_وسير_وسير_وبينابي_أنواع": "cybrid_api_id.model.user.User.openapi_types",
    "سيبريد_ابي_يد_يكسيبتيونس_ابي_اتريبوت_خطأ": "cybrid_api_id.exceptions.ApiAttributeError",
    "سيبريد_ابي_يد_يكسيبتيونس_ابي_استثناء": "cybrid_api_id.exceptions.ApiException",
    "سيبريد_ابي_يد_يكسيبتيونس_ابي_قيمة_خطأ": "cybrid_api_id.exceptions.ApiValueError",
    "سيبريد_ابي_يد_يكسيبتيونس_ابي_مفتاح_خطأ": "cybrid_api_id.exceptions.ApiKeyError",
    "سيبريد_ابي_يد_يكسيبتيونس_ابي_نوع_خطأ": "cybrid_api_id.exceptions.ApiTypeError",
    "سيبريد_ابي_يد_يكسيبتيونس_افتح_ابي_استثناء": "cybrid_api_id.exceptions.OpenApiException",
    "سيبريد_ابي_يد_يكسيبتيونس_ريندير_مسار": "cybrid_api_id.exceptions.render_path",
    "سيبريد_ابي_يد_يكسيبتيونس_سيرفيك_استثناء": "cybrid_api_id.exceptions.ServiceException",
    "سيبريد_ابي_يد_يكسيبتيونس_فوربيدين_استثناء": "cybrid_api_id.exceptions.ForbiddenException",
    "سيبريد_ابي_يد_يكسيبتيونس_نوت_فاوند_استثناء": "cybrid_api_id.exceptions.NotFoundException",
    "سيبريد_ابي_يد_يكسيبتيونس_وناوثوريزيد_استثناء": "cybrid_api_id.exceptions.UnauthorizedException",
}

CYBRID_API_ID_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['cybrid_api_id', 'cybrid_api_id.api.bank_applications_idp_api', 'cybrid_api_id.api.customer_tokens_idp_api', 'cybrid_api_id.api.organization_applications_idp_api', 'cybrid_api_id.api.users_idp_api', 'cybrid_api_id.api_client', 'cybrid_api_id.configuration', 'cybrid_api_id.exceptions', 'cybrid_api_id.model.access_token', 'cybrid_api_id.model.access_token_list', 'cybrid_api_id.model.application', 'cybrid_api_id.model.application_list', 'cybrid_api_id.model.application_with_secret', 'cybrid_api_id.model.application_with_secret_all_of', 'cybrid_api_id.model.authorization', 'cybrid_api_id.model.authorization_list', 'cybrid_api_id.model.customer_token', 'cybrid_api_id.model.error_response', 'cybrid_api_id.model.list_request_page', 'cybrid_api_id.model.list_request_per_page', 'cybrid_api_id.model.patch_application', 'cybrid_api_id.model.patch_authorization', 'cybrid_api_id.model.patch_user', 'cybrid_api_id.model.post_bank_application', 'cybrid_api_id.model.post_customer_token', 'cybrid_api_id.model.post_organization_application', 'cybrid_api_id.model.post_throttle_tier', 'cybrid_api_id.model.post_user', 'cybrid_api_id.model.throttle_tier', 'cybrid_api_id.model.user', 'cybrid_api_id.model.user_list', 'cybrid_api_id.model_utils', 'cybrid_api_id.rest']
IMPORT_CHECK = r"(?<![\w.])(?:cybrid_api_id)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CYBRID_API_ID_PYTHON_HELP = [
    "# cybrid_api_id_python - مكتبة cybrid_api_id للغة APL",
]

_CYBRID_API_ID_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cybrid_api_id_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CYBRID_API_ID_PYTHON_CONSTS:
        return CYBRID_API_ID_PYTHON_CONSTS[word]
    if word in CYBRID_API_ID_PYTHON_FUNCS:
        return CYBRID_API_ID_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CYBRID_API_ID_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CYBRID_API_ID_PYTHON_TOKEN.sub(_cybrid_api_id_python_replace, text)
