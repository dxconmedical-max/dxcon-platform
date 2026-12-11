"""Blueprint registration helpers."""

from app.web.box_qr import box_qr_web_bp
from app.api.box_qr.routes import box_qr_bp
from app.web.logistics_v2 import logistics_v2_web_bp
from app.api.logistics_v2.routes import logistics_v2_bp
from app.web.shipments import shipments_web_bp
from app.api.shipments.routes import shipments_bp
from app.api.result_files.routes import result_files_bp
from app.web.monitor import monitor_web_bp
from app.api.system.routes import system_bp
from app.api.mdm.routes import mdm_bp
from app.api.partner_foundation.routes import partner_foundation_bp
from app.api.reception_workspace.routes import reception_workspace_bp
from app.api.booking_requests.routes import booking_requests_bp
from app.api.test_finder.routes import test_finder_bp
from app.api.result_quick_check.routes import result_quick_check_bp
from app.api.demo_requests.routes import demo_requests_bp
from app.api.clinic_orders.routes import clinic_orders_bp, clinic_requests_staff_bp
from app.api.addons.routes import addons_bp
from app.api.clinic_billing.routes import clinic_billing_bp
from app.api.lab_payables.routes import lab_payables_bp
from app.api.crm_sales.routes import crm_sales_bp
from app.api.admin_test_catalog.routes import admin_test_catalog_bp
from app.api.lab_workspace.routes import lab_workspace_bp
from app.api.role_dashboards.routes import role_dashboards_bp
from app.api.reporting_engine.routes import reporting_engine_bp
from app.api.portal_workspace.routes import portal_doctor_bp, portal_patient_bp
from app.api.executive_platform.routes import executive_platform_bp
from app.api.files.routes import files_bp
from app.api.ai_platform.routes import ai_platform_bp
from app.api.ai_v2.routes import ai_interpret_v2_bp
from app.api.security.routes import security_api_bp
from app.api.live_location.routes import live_location_bp
from app.api.ops_board.routes import ops_board_bp
from app.api.reference_import.routes import reference_import_bp
from app.api.momo_payments.routes import momo_payments_bp
from app.api.result_links.routes import result_links_bp
from app.api.ops.routes import ops_bp
from app.web.home import home_web_bp
from app.web.launch_ui import launch_ui_bp
from app.web.business_ui import business_ui_bp
from app.web.mdm_admin import mdm_web_bp
from app.web.partner_foundation_admin import partner_foundation_web_bp
from app.web.reception_workspace_web import reception_workspace_web_bp
from app.web.lab_workspace_web import lab_workspace_web_bp
from app.web.reporting_engine_web import reporting_engine_web_bp
from app.web.doctor_portal_web import doctor_portal_workspace_web_bp
from app.web.patient_portal_web import patient_portal_workspace_web_bp
from app.web.executive_platform_web import executive_platform_web_bp
from app.web.production_gateway_web import production_gateway_web_bp
from app.web.executive_v9 import executive_v9_bp
from app.web.crm_v2 import crm_v2_web_bp
from app.web.reception import reception_web_bp
from app.web.integration_hub import integration_hub_web_bp
from app.web.ai_clinical import ai_clinical_web_bp
from app.web.iot_logistics import iot_logistics_web_bp
from app.web.standards_advanced import standards_advanced_web_bp
from app.web.developer_portal import developer_portal_web_bp
from app.web.enterprise_analytics import enterprise_analytics_web_bp
from app.web.security_compliance import security_compliance_web_bp
from app.web.monitoring_center import monitoring_center_web_bp
from app.web.backup_recovery import backup_recovery_web_bp
from app.web.tenant_isolation import tenant_isolation_web_bp
from app.web.production_deployment import production_deployment_web_bp
from app.web.pilot_status import pilot_status_web_bp
from app.web.release_management import release_management_web_bp
from app.web.user_guides import user_guides_web_bp
from app.web.executive_metrics import executive_metrics_web_bp
from app.web.ai_operations import ai_operations_web_bp
from app.web.operations_runbooks import operations_runbooks_web_bp
from app.web.release_control import release_control_web_bp
from app.web.pilot_toolkit import pilot_toolkit_web_bp
from app.web.readiness_pack import readiness_pack_web_bp
from app.web.multi_tenant_foundation import multi_tenant_foundation_web_bp
from app.web.marketplace_platform import marketplace_platform_web_bp
from app.web.ai_copilot import ai_copilot_web_bp
from app.web.mobile_platform import mobile_platform_web_bp
from app.web.device_gateway import device_gateway_web_bp
from app.web.voice_platform import voice_platform_web_bp
from app.web.data_warehouse import data_warehouse_web_bp
from app.web.population_health import population_health_web_bp
from app.web.white_label import white_label_web_bp
from app.web.federation_platform import federation_platform_web_bp
from app.web.intelligent_healthcare import intelligent_healthcare_web_bp
from app.web.regional_cloud import regional_cloud_web_bp
from app.web.healthcare_ecosystem import healthcare_ecosystem_web_bp
from app.web.pilot_pages import pilot_pages_bp
from app.web.finance import finance_web_bp

from app.api.auth.routes import auth_bp
from app.api.admin.routes import admin_bp
from app.api.patients.routes import patients_bp
from app.api.reception.routes import reception_bp
from app.api.integration_hub.routes import integration_hub_bp
from app.api.ai_clinical.routes import ai_clinical_bp
from app.api.iot_logistics.routes import iot_logistics_bp
from app.api.standards_advanced.routes import standards_advanced_bp
from app.api.developer_portal.routes import developer_portal_bp
from app.api.enterprise_analytics.routes import enterprise_analytics_bp
from app.api.security_compliance.routes import security_compliance_bp
from app.api.monitoring_center.routes import monitoring_center_bp
from app.api.backup_recovery.routes import backup_recovery_bp
from app.api.tenant_isolation.routes import tenant_isolation_bp
from app.api.production_deployment.routes import production_deployment_bp
from app.api.pilot_status.routes import pilot_status_bp
from app.api.release_management.routes import release_management_bp
from app.api.user_guides.routes import user_guides_bp
from app.api.executive_metrics.routes import executive_metrics_bp
from app.api.ai_operations.routes import ai_operations_bp
from app.api.operations_runbooks.routes import operations_runbooks_bp
from app.api.release_control.routes import release_control_bp
from app.api.pilot_toolkit.routes import pilot_toolkit_bp
from app.api.readiness_pack.routes import readiness_pack_bp
from app.api.multi_tenant_foundation.routes import multi_tenant_foundation_bp
from app.api.marketplace_platform.routes import marketplace_platform_bp
from app.api.ai_copilot.routes import ai_copilot_bp
from app.api.mobile_platform.routes import mobile_platform_bp
from app.api.device_gateway.routes import device_gateway_bp
from app.api.voice_platform.routes import voice_platform_bp
from app.api.data_warehouse.routes import data_warehouse_bp
from app.api.population_health.routes import population_health_bp
from app.api.white_label.routes import white_label_bp
from app.api.federation_platform.routes import federation_platform_bp
from app.api.intelligent_healthcare.routes import intelligent_healthcare_bp
from app.api.regional_cloud.routes import regional_cloud_bp
from app.api.healthcare_ecosystem.routes import healthcare_ecosystem_bp
from app.api.laboratories.routes import laboratories_bp
from app.api.staff_profiles.routes import staff_profiles_bp
from app.api.report_logos.routes import report_logos_bp
from app.api.test_catalogs.routes import test_catalogs_bp
from app.api.orders.routes import orders_bp
from app.api.order_items.routes import order_items_bp
from app.api.sample_collections.routes import sample_collections_bp
from app.api.test_results.routes import test_results_bp
from app.api.companies.routes import companies_bp
from app.api.marketplace.routes import marketplace_bp
from app.api.partners.routes import partners_bp
from app.api.scheduling.routes import scheduling_bp
from app.api.order_lifecycle.routes import order_lifecycle_bp
from app.api.collector_operations.routes import collector_operations_bp
from app.api.order_execution.routes import order_execution_bp
from app.api.billing.routes import billing_bp
from app.api.partner_portal.routes import partner_portal_bp
from app.api.reporting.routes import reporting_bp
from app.api.results.routes import results_bp
from app.api.interpretation.routes import interpretation_bp, reference_ranges_bp
from app.api.notifications.routes import notifications_bp, notification_templates_bp
from app.api.patient_portal.routes import patient_portal_bp
from app.api.clinic_portal.routes import clinic_portal_bp
from app.api.doctor_portal.routes import doctor_portal_bp
from app.api.contracts.routes import contracts_bp
from app.api.contract_prices.routes import contract_prices_bp
from app.api.invoices.routes import invoices_bp
from app.api.payments.routes import payments_bp
from app.api.integrations.routes import integrations_bp
from app.api.iot.routes import iot_bp
from app.api.dashboard.routes import dashboard_bp
from app.api.seeds.routes import seeds_bp
from app.api.mobile.routes import mobile_bp
from app.mobile_mvp.routes import mobile_mvp_bp
from app.api.pilot_readiness.routes import pilot_readiness_bp
from app.api.operations_center.routes import operations_center_bp
from app.web.operations_center_web import operations_center_web_bp
from app.api.workflow.routes import workflow_bp
from app.api.home_collections.routes import home_collections_bp
from app.api.sample_trackings.routes import sample_trackings_bp
from app.api.incidents.routes import incidents_bp
from app.api.admin_security.routes import admin_security_bp

from app.web.auth import auth_web_bp
from app.web.dashboard import dashboard_web_bp
from app.web.patients import patients_web_bp
from app.web.companies import companies_web_bp
from app.web.marketplace import marketplace_web_bp
from app.core.web_auth_gate import init_web_auth_gate
from app.core.external_role_gate import init_external_role_gate
from app.core.api_extra_gate import init_api_extra_gate
from app.api.clinic_results.routes import clinic_results_bp
from app.web.partners import partners_web_bp
from app.web.scheduling import scheduling_web_bp
from app.web.order_lifecycle import order_lifecycle_web_bp
from app.web.collector_operations import collector_operations_web_bp
from app.web.order_execution import order_execution_web_bp
from app.web.partner_portal_v2 import partner_portal_web_bp
from app.web.reporting_bi import reporting_bi_web_bp
from app.web.result_gateway import result_gateway_web_bp
from app.web.interpretation_admin import interpretation_admin_web_bp
from app.web.patient_portal_v2 import patient_portal_v2_web_bp
from app.web.clinic_portal_v2 import clinic_portal_v2_web_bp
from app.web.doctor_portal_v2 import doctor_portal_v2_web_bp
from app.web.billing_invoice_v2 import billing_invoice_web_bp
from app.web.payment_gateway_v2 import payment_gateway_web_bp
from app.web.integrations_v2 import integrations_web_bp
from app.web.iot_cold_chain_v2 import iot_web_bp
from app.web.contracts import contracts_web_bp
from app.web.orders import orders_web_bp
from app.web.invoices import invoices_web_bp
from app.web.payments import payments_web_bp
from app.web.order_items import order_items_web_bp
from app.web.test_results import test_results_web_bp
from app.web.reports import reports_web_bp
from app.web.report_pdf import report_pdf_web_bp
from app.web.patient_portal import patient_portal_web_bp
from app.web.doctor_portal import doctor_portal_web_bp
from app.web.home_collections import home_collections_web_bp
from app.web.collector_portal import collector_portal_web_bp
from app.web.sample_tracking import sample_tracking_web_bp
from app.web.result_upload import result_upload_web_bp

from app.api.transport_boxes.routes import transport_boxes_bp
from app.web.transport_boxes import transport_boxes_web_bp
from app.web.drivers import drivers_web_bp
from app.web.dispatch import dispatch_web_bp
from app.web.dispatch_optimizer import dispatch_optimizer_web_bp
from app.web.lab_worklist import lab_worklist_bp
from app.web.result_verify import result_verify_web_bp
from app.web.analytics import analytics_web_bp
from app.api.ai_cds.routes import ai_cds_bp
from app.api.ai.routes_v2 import ai_v2_bp
from app.api.alerts.routes import alerts_bp
from app.web.alerts import alerts_web_bp
from app.web.operations_timeline import operations_timeline_web_bp
from app.web.operations import operations_web_bp
from app.web.collector_kpi import collector_kpi_web_bp
from app.web.executive import executive_web_bp
from app.web.executive_v8 import executive_v8_bp
from app.web.incidents import incidents_web_bp
from app.web.tat_kpi import tat_kpi_web_bp
from app.web.dispatch_performance import dispatch_performance_web_bp
from app.api.patient_mobile.routes import patient_mobile_bp
from app.web.doctor_kpi import doctor_kpi_web_bp
from app.web.logistics import logistics_web_bp
from app.web.collector_mobile import collector_mobile_web_bp
from app.web.sample_public import sample_public_web_bp
from app.web.crm import crm_web_bp
from app.api.collector.routes import collector_bp
from app.web.collector_console import collector_console_web_bp
from app.web.audit_center import audit_center_web_bp
from app.api.ai_v2.batch import ai_batch_bp
from app.api.crm.routes import crm_bp
from app.api.lab.routes import lab_bp
from app.api.logistics.routes import logistics_platform_bp
from app.api.federation.routes import federation_bp
from app.web.federation import federation_web_bp
from app.web.ai_cds import ai_cds_web_bp
from app.api.knowledge.routes import (
    biomarkers_bp,
    correlations_bp,
    diseases_bp,
    guidelines_bp,
    knowledge_bp,
)
from app.web.knowledge_engine import knowledge_web_bp
from app.api.communication.routes import (
    events_bp as communication_events_bp,
    hub_notifications_bp,
    templates_bp as communication_templates_bp,
    webhooks_bp as communication_webhooks_bp,
)
from app.web.communication_hub import communication_hub_web_bp
from app.api.enterprise.routes import (
    audit_bp as enterprise_audit_bp,
    enterprise_admin_bp,
    enterprise_security_bp,
    licenses_bp as enterprise_licenses_bp,
    tenants_bp as enterprise_tenants_bp,
)
from app.web.enterprise_platform import enterprise_web_bp
from app.api.connectors.routes import connectors_bp
from app.integration.routes import integration_platform_bp as integration_foundation_bp
from app.patient_marketplace.routes import patient_marketplace_bp
from app.api.integration_platform.routes import (
    events_bp as integration_events_bp,
    plugins_bp as integration_plugins_bp,
    queue_bp as integration_queue_bp,
    sandbox_bp as integration_sandbox_bp,
    webhooks_bp as integration_webhooks_bp,
)
from app.web.integration_platform import integration_platform_web_bp
from app.api.api_platform.routes import api_platform_bp
from app.web.api_platform import api_platform_web_bp
from app.api.standards.routes import standards_bp
from app.web.healthcare_standards import healthcare_standards_web_bp
from app.api.notification_center.routes import notification_center_bp
from app.web.notification_center import notification_center_web_bp
from app.api.observability.routes import (
    observability_alerts_bp,
    observability_health_root_bp,
    observability_metrics_bp,
    observability_prometheus_bp,
)
from app.web.observability_platform import observability_web_bp
from app.api.operations.routes import operations_bp
from app.web.operations_platform import operations_platform_web_bp
from app.api.infrastructure.routes import infrastructure_bp
from app.web.deployment_infrastructure import deployment_infra_web_bp
from app.notifications.notification_service import NotificationEventSubscriber


def register_blueprints(app):
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(patients_bp)
    app.register_blueprint(reception_bp)
    app.register_blueprint(integration_hub_bp)
    app.register_blueprint(ai_clinical_bp)
    app.register_blueprint(iot_logistics_bp)
    app.register_blueprint(standards_advanced_bp)
    app.register_blueprint(developer_portal_bp)
    app.register_blueprint(enterprise_analytics_bp)
    app.register_blueprint(security_compliance_bp)
    app.register_blueprint(monitoring_center_bp)
    app.register_blueprint(backup_recovery_bp)
    app.register_blueprint(tenant_isolation_bp)
    app.register_blueprint(production_deployment_bp)
    app.register_blueprint(pilot_status_bp)
    app.register_blueprint(release_management_bp)
    app.register_blueprint(user_guides_bp)
    app.register_blueprint(executive_metrics_bp)
    app.register_blueprint(ai_operations_bp)
    app.register_blueprint(operations_runbooks_bp)
    app.register_blueprint(release_control_bp)
    app.register_blueprint(pilot_toolkit_bp)
    app.register_blueprint(readiness_pack_bp)
    app.register_blueprint(multi_tenant_foundation_bp)
    app.register_blueprint(marketplace_platform_bp)
    app.register_blueprint(ai_copilot_bp)
    app.register_blueprint(mobile_platform_bp)
    app.register_blueprint(device_gateway_bp)
    app.register_blueprint(voice_platform_bp)
    app.register_blueprint(data_warehouse_bp)
    app.register_blueprint(population_health_bp)
    app.register_blueprint(white_label_bp)
    app.register_blueprint(federation_platform_bp)
    app.register_blueprint(intelligent_healthcare_bp)
    app.register_blueprint(regional_cloud_bp)
    app.register_blueprint(healthcare_ecosystem_bp)
    app.register_blueprint(laboratories_bp)
    app.register_blueprint(staff_profiles_bp)
    app.register_blueprint(report_logos_bp)
    app.register_blueprint(test_catalogs_bp)
    app.register_blueprint(orders_bp)
    app.register_blueprint(order_items_bp)
    app.register_blueprint(sample_collections_bp)
    app.register_blueprint(test_results_bp)
    app.register_blueprint(ai_cds_bp)
    app.register_blueprint(ai_v2_bp)
    app.register_blueprint(companies_bp)
    app.register_blueprint(marketplace_bp)
    app.register_blueprint(partners_bp)
    app.register_blueprint(scheduling_bp)
    app.register_blueprint(order_lifecycle_bp)
    app.register_blueprint(collector_operations_bp)
    app.register_blueprint(order_execution_bp)
    app.register_blueprint(billing_bp)
    app.register_blueprint(partner_portal_bp)
    app.register_blueprint(reporting_bp)
    app.register_blueprint(results_bp)
    app.register_blueprint(interpretation_bp)
    app.register_blueprint(reference_ranges_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(notification_templates_bp)
    app.register_blueprint(patient_portal_bp)
    app.register_blueprint(clinic_portal_bp)
    app.register_blueprint(doctor_portal_bp)
    app.register_blueprint(contracts_bp)
    app.register_blueprint(contract_prices_bp)
    app.register_blueprint(invoices_bp)
    app.register_blueprint(payments_bp)
    app.register_blueprint(integrations_bp)
    app.register_blueprint(iot_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(seeds_bp)
    app.register_blueprint(mobile_bp)
    app.register_blueprint(mobile_mvp_bp)
    app.register_blueprint(pilot_readiness_bp)
    app.register_blueprint(operations_center_bp)
    app.register_blueprint(workflow_bp)
    app.register_blueprint(home_collections_bp)
    app.register_blueprint(sample_trackings_bp)
    app.register_blueprint(incidents_bp)

    app.register_blueprint(auth_web_bp)
    app.register_blueprint(dashboard_web_bp)
    app.register_blueprint(patients_web_bp)
    app.register_blueprint(companies_web_bp)
    app.register_blueprint(marketplace_web_bp)
    init_web_auth_gate(app)
    init_external_role_gate(app)
    init_api_extra_gate(app)
    app.register_blueprint(clinic_results_bp)
    app.register_blueprint(partners_web_bp)
    app.register_blueprint(scheduling_web_bp)
    app.register_blueprint(order_lifecycle_web_bp)
    app.register_blueprint(collector_operations_web_bp)
    app.register_blueprint(order_execution_web_bp)
    app.register_blueprint(partner_portal_web_bp)
    app.register_blueprint(reporting_bi_web_bp)
    app.register_blueprint(contracts_web_bp)
    app.register_blueprint(orders_web_bp)
    app.register_blueprint(invoices_web_bp)
    app.register_blueprint(payments_web_bp)
    app.register_blueprint(order_items_web_bp)
    app.register_blueprint(result_gateway_web_bp)
    app.register_blueprint(interpretation_admin_web_bp)
    app.register_blueprint(patient_portal_v2_web_bp)
    app.register_blueprint(clinic_portal_v2_web_bp)
    app.register_blueprint(doctor_portal_v2_web_bp)
    app.register_blueprint(billing_invoice_web_bp)
    app.register_blueprint(payment_gateway_web_bp)
    app.register_blueprint(integrations_web_bp)
    app.register_blueprint(iot_web_bp)
    app.register_blueprint(test_results_web_bp)
    app.register_blueprint(reports_web_bp)
    app.register_blueprint(report_pdf_web_bp)
    app.register_blueprint(patient_portal_web_bp)
    app.register_blueprint(doctor_portal_web_bp)
    app.register_blueprint(home_collections_web_bp)
    app.register_blueprint(collector_portal_web_bp)
    app.register_blueprint(sample_tracking_web_bp)
    app.register_blueprint(result_upload_web_bp)
    app.register_blueprint(transport_boxes_bp)
    app.register_blueprint(transport_boxes_web_bp)
    app.register_blueprint(drivers_web_bp)
    app.register_blueprint(dispatch_web_bp)
    app.register_blueprint(dispatch_optimizer_web_bp)
    app.register_blueprint(lab_worklist_bp)
    app.register_blueprint(result_verify_web_bp)
    app.register_blueprint(analytics_web_bp)
    app.register_blueprint(alerts_bp)
    app.register_blueprint(alerts_web_bp)
    app.register_blueprint(operations_web_bp) 
    app.register_blueprint(operations_timeline_web_bp)
    app.register_blueprint(collector_kpi_web_bp)
    app.register_blueprint(executive_web_bp)
    app.register_blueprint(executive_v8_bp)
    app.register_blueprint(incidents_web_bp)
    app.register_blueprint(tat_kpi_web_bp)
    app.register_blueprint(dispatch_performance_web_bp)
    app.register_blueprint(patient_mobile_bp)
    app.register_blueprint(doctor_kpi_web_bp)
    app.register_blueprint(logistics_web_bp)
    app.register_blueprint(collector_mobile_web_bp)
    app.register_blueprint(sample_public_web_bp)
    app.register_blueprint(crm_web_bp)
    app.register_blueprint(collector_bp)
    app.register_blueprint(collector_console_web_bp)
    app.register_blueprint(finance_web_bp)
    app.register_blueprint(crm_v2_web_bp)
    app.register_blueprint(executive_v9_bp)
    app.register_blueprint(reception_web_bp)
    app.register_blueprint(integration_hub_web_bp)
    app.register_blueprint(ai_clinical_web_bp)
    app.register_blueprint(iot_logistics_web_bp)
    app.register_blueprint(standards_advanced_web_bp)
    app.register_blueprint(developer_portal_web_bp)
    app.register_blueprint(enterprise_analytics_web_bp)
    app.register_blueprint(security_compliance_web_bp)
    app.register_blueprint(monitoring_center_web_bp)
    app.register_blueprint(operations_center_web_bp)
    app.register_blueprint(backup_recovery_web_bp)
    app.register_blueprint(tenant_isolation_web_bp)
    app.register_blueprint(production_deployment_web_bp)
    app.register_blueprint(pilot_status_web_bp)
    app.register_blueprint(release_management_web_bp)
    app.register_blueprint(user_guides_web_bp)
    app.register_blueprint(executive_metrics_web_bp)
    app.register_blueprint(ai_operations_web_bp)
    app.register_blueprint(operations_runbooks_web_bp)
    app.register_blueprint(release_control_web_bp)
    app.register_blueprint(pilot_toolkit_web_bp)
    app.register_blueprint(readiness_pack_web_bp)
    app.register_blueprint(multi_tenant_foundation_web_bp)
    app.register_blueprint(marketplace_platform_web_bp)
    app.register_blueprint(ai_copilot_web_bp)
    app.register_blueprint(mobile_platform_web_bp)
    app.register_blueprint(device_gateway_web_bp)
    app.register_blueprint(voice_platform_web_bp)
    app.register_blueprint(data_warehouse_web_bp)
    app.register_blueprint(population_health_web_bp)
    app.register_blueprint(white_label_web_bp)
    app.register_blueprint(federation_platform_web_bp)
    app.register_blueprint(intelligent_healthcare_web_bp)
    app.register_blueprint(regional_cloud_web_bp)
    app.register_blueprint(healthcare_ecosystem_web_bp)
    app.register_blueprint(pilot_pages_bp)
    app.register_blueprint(reporting_engine_web_bp)
    app.register_blueprint(executive_platform_web_bp)
    app.register_blueprint(production_gateway_web_bp)
    app.register_blueprint(doctor_portal_workspace_web_bp)
    app.register_blueprint(patient_portal_workspace_web_bp)
    app.register_blueprint(launch_ui_bp)
    app.register_blueprint(business_ui_bp)
    app.register_blueprint(mdm_web_bp)
    app.register_blueprint(mdm_bp)
    app.register_blueprint(partner_foundation_web_bp)
    app.register_blueprint(partner_foundation_bp)
    app.register_blueprint(reception_workspace_web_bp)
    app.register_blueprint(reception_workspace_bp)
    app.register_blueprint(booking_requests_bp)
    app.register_blueprint(test_finder_bp)
    app.register_blueprint(result_quick_check_bp)
    app.register_blueprint(demo_requests_bp)
    app.register_blueprint(clinic_orders_bp)
    app.register_blueprint(clinic_requests_staff_bp)
    app.register_blueprint(addons_bp)
    app.register_blueprint(clinic_billing_bp)
    app.register_blueprint(lab_payables_bp)
    app.register_blueprint(crm_sales_bp)
    app.register_blueprint(admin_test_catalog_bp)
    app.register_blueprint(lab_workspace_web_bp)
    app.register_blueprint(lab_workspace_bp)
    app.register_blueprint(role_dashboards_bp)
    app.register_blueprint(reporting_engine_bp)
    app.register_blueprint(portal_doctor_bp)
    app.register_blueprint(portal_patient_bp)
    app.register_blueprint(executive_platform_bp)
    app.register_blueprint(home_web_bp)
    app.register_blueprint(ops_bp)
    app.register_blueprint(security_api_bp)
    app.register_blueprint(live_location_bp)
    app.register_blueprint(ops_board_bp)
    app.register_blueprint(reference_import_bp)
    app.register_blueprint(momo_payments_bp)
    app.register_blueprint(result_links_bp)
    app.register_blueprint(ai_interpret_v2_bp)
    app.register_blueprint(audit_center_web_bp)
    app.register_blueprint(admin_security_bp)
    app.register_blueprint(ai_batch_bp)
    app.register_blueprint(system_bp)
    app.register_blueprint(files_bp)
    app.register_blueprint(ai_platform_bp)
    app.register_blueprint(crm_bp)
    app.register_blueprint(lab_bp)
    app.register_blueprint(logistics_platform_bp)
    app.register_blueprint(monitor_web_bp)
    app.register_blueprint(result_files_bp)
    app.register_blueprint(shipments_bp)
    app.register_blueprint(shipments_web_bp)
    app.register_blueprint(logistics_v2_bp)
    app.register_blueprint(logistics_v2_web_bp)
    app.register_blueprint(box_qr_bp)
    app.register_blueprint(box_qr_web_bp)
    app.register_blueprint(federation_bp)
    app.register_blueprint(federation_web_bp)
    app.register_blueprint(ai_cds_web_bp)
    app.register_blueprint(knowledge_bp)
    app.register_blueprint(guidelines_bp)
    app.register_blueprint(biomarkers_bp)
    app.register_blueprint(diseases_bp)
    app.register_blueprint(correlations_bp)
    app.register_blueprint(knowledge_web_bp)
    app.register_blueprint(hub_notifications_bp)
    app.register_blueprint(communication_templates_bp)
    app.register_blueprint(communication_webhooks_bp)
    app.register_blueprint(communication_events_bp)
    app.register_blueprint(communication_hub_web_bp)
    app.register_blueprint(enterprise_admin_bp)
    app.register_blueprint(enterprise_tenants_bp)
    app.register_blueprint(enterprise_licenses_bp)
    app.register_blueprint(enterprise_security_bp)
    app.register_blueprint(enterprise_audit_bp)
    app.register_blueprint(enterprise_web_bp)
    app.register_blueprint(integration_plugins_bp)
    app.register_blueprint(connectors_bp)
    app.register_blueprint(integration_events_bp)
    app.register_blueprint(integration_webhooks_bp)
    app.register_blueprint(integration_queue_bp)
    app.register_blueprint(integration_sandbox_bp)
    app.register_blueprint(integration_foundation_bp)
    app.register_blueprint(patient_marketplace_bp)
    app.register_blueprint(integration_platform_web_bp)
    app.register_blueprint(api_platform_bp)
    app.register_blueprint(api_platform_web_bp)
    app.register_blueprint(standards_bp)
    app.register_blueprint(healthcare_standards_web_bp)
    app.register_blueprint(notification_center_bp)
    app.register_blueprint(notification_center_web_bp)
    app.register_blueprint(observability_metrics_bp)
    app.register_blueprint(observability_prometheus_bp)
    app.register_blueprint(observability_health_root_bp)
    app.register_blueprint(observability_alerts_bp)
    app.register_blueprint(observability_web_bp)
    app.register_blueprint(operations_bp)
    app.register_blueprint(operations_platform_web_bp)
    app.register_blueprint(infrastructure_bp)
    app.register_blueprint(deployment_infra_web_bp)
    NotificationEventSubscriber.register()
