# Project context

Purpose: validate a read-only AI project assistant against a synthetic booking application.

Architecture: app.py is the entry point; catalog.py stores synthetic listings; pricing.py implements calculation; tests/test_pricing.py defines expected behavior. Python standard library only.

Business rules: cleaning fee applies once per stay, refundable deposit is separate from total, nights must be positive. Do not deploy this fixture as a real booking service.
