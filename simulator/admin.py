from django.contrib import admin
from .models import Scenario, DecisionOption, UserScenarioLog

# 1. Configure the "Inline" editor
# This lets you add choices directly inside the Scenario page
class DecisionOptionInline(admin.TabularInline):
    model = DecisionOption
    extra = 3  # Shows 3 empty rows by default (perfect for Invest/Save/Spend)
    fields = ('text', 'decision_type', 'balance_impact', 'confidence_delta', 'risk_score_delta', 'future_growth_rate', 'mentor_feedback', 'why_it_matters')

# 2. Configure the Main Scenario Admin
class ScenarioAdmin(admin.ModelAdmin):
    list_display = ('title', 'starting_balance', 'id')
    inlines = [DecisionOptionInline]  # Connects the inline editor above

# 3. Configure the Logs (to see user results)
class LogAdmin(admin.ModelAdmin):
    list_display = ('user', 'scenario', 'final_balance', 'date_played')
    list_filter = ('scenario', 'date_played')
    readonly_fields = ('user', 'scenario', 'final_balance', 'date_played')

# 4. Register them
admin.site.register(Scenario, ScenarioAdmin)
admin.site.register(UserScenarioLog, LogAdmin)