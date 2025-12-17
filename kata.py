"""
VendorIQ - Vendor Risk Management Platform
Data Model Kata

=== SCENARIO ===

You're designing VendorIQ, a B2B SaaS platform for vendor risk management.
Companies use it to:
- Track their vendors (suppliers, partners, contractors)
- Assess vendor risks (security, compliance, financial)
- Enrich vendor data from external sources (can take minutes)
- Discover related entities (subsidiaries, parent companies)

=== YOUR TASK ===

Design the Pydantic data models for this system.

Consider:
- Multiple companies use this platform (multi-tenant)
- Users have different roles and permissions
- Some operations are fast (CRUD), some are slow (enrichment, risk scoring)
- Vendors get enriched with external data asynchronously

=== STARTER CODE ===
"""

from pydantic import BaseModel, Field
from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional
from enum import Enum


# Example model - delete this and build your own
class Example(BaseModel):
    """Example"""
    id: UUID = Field(default_factory=uuid4)
    fk_id: UUID
    created_at: datetime = Field(default_factory=datetime.timezone.utc)
    updated_at: datetime = Field(default_factory=datetime.timezone.utc)
    created_by: Optional[UUID] = None  # User ID who created this


# === YOUR MODELS BELOW ===


# =============================================================================
# === PART 2: API DESIGN (if time permits) ====================================
# =============================================================================
"""
=== API DESIGN EXERCISE ===

Using your Pydantic models as the foundation, design the REST API endpoints.

For each endpoint, specify:
1. HTTP method and path
2. Input - request body or query parameters
3. Output - response structure
4. DB query approach - how would you fetch/mutate the data?

Focus on these core areas:

VENDORS
- List vendors (with filtering/search)
- Create a vendor
- Get vendor details
- Trigger enrichment for a vendor

RISK ASSESSMENTS
- Create an assessment for a vendor
- Get assessment with findings

ASYNC JOBS
- Get job status
- List jobs for the tenant

=== QUESTIONS TO CONSIDER ===

- How do you ensure tenant isolation in every query?
- What gets returned immediately vs. requires polling a job?
- How do you handle pagination for list endpoints?
- What does error response structure look like?

=== STARTER TEMPLATE ===

### [Endpoint Name]

**`METHOD /path`**

**Description:** What does this do?

**Input:**
{
  // request body or query params
}

**Output:**
{
  // response structure
}

**DB Query Approach:**
- How do you query/mutate?
- What's the WHERE clause for tenant isolation?
- Any joins needed?

"""

# === YOUR API DESIGN BELOW ===
