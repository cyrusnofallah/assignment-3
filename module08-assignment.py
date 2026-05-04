# module08-assignment.py
# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System

# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Create a dictionary of service categories and hourly rates
services = {
    "Web Development": 150,
    "Data Analysis": 175,
    "Cybersecurity": 220,
    "Cloud Consulting": 200,
    "IT Support": 95
}

# TODO 2: Create customer dictionaries
customer1 = {
    "company_name": "ABC Corp",
    "contact_person": "John Smith",
    "email": "johnsmith@abccorp.com",
    "phone": "813-555-1001"
}

customer2 = {
    "company_name": "SunTech Solutions",
    "contact_person": "Maria Lopez",
    "email": "mlopez@suntech.com",
    "phone": "813-555-1002"
}

customer3 = {
    "company_name": "GreenLine Logistics",
    "contact_person": "David Brown",
    "email": "dbrown@greenline.com",
    "phone": "813-555-1003"
}

customer4 = {
    "company_name": "Peak Financial",
    "contact_person": "Sarah Johnson",
    "email": "sjohnson@peakfinancial.com",
    "phone": "813-555-1004"
}

# TODO 3: Create a master customers dictionary
customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4
}

# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)
for customer_id, info in customers.items():
    print(f"Customer ID: {customer_id}")
    for key, value in info.items():
        print(f"{key}: {value}")
    print()

# TODO 5: Look up specific customers
c002_info = customers["C002"]
c003_contact = customers["C003"]["contact_person"]
c999_info = customers.get("C999", "Customer not found")

print("\n\nCustomer Lookups:")
print("-" * 60)
print("C002 Info:", c002_info)
print("C003 Contact Person:", c003_contact)
print("C999 Info:", c999_info)

# TODO 6: Update customer information
customers["C001"]["phone"] = "813-555-9999"
customers["C002"]["industry"] = "Technology"

print("\n\nUpdating Customer Information:")
print("-" * 60)
print("Updated C001:", customers["C001"])
print("Updated C002:", customers["C002"])

# TODO 7: Create project dictionaries for each customer
projects = {
    "C001": [
        {"name": "Website Redesign", "service": "Web Development", "hours": 100, "budget": 18000},
        {"name": "Tech Support Setup", "service": "IT Support", "hours": 30, "budget": 3000}
    ],
    "C002": [
        {"name": "Sales Dashboard", "service": "Data Analysis", "hours": 80, "budget": 14000}
    ],
    "C003": [
        {"name": "Security Audit", "service": "Cybersecurity", "hours": 60, "budget": 15000},
        {"name": "Cloud Migration", "service": "Cloud Consulting", "hours": 70, "budget": 16000}
    ],
    "C004": [
        {"name": "Client Portal", "service": "Web Development", "hours": 90, "budget": 17000}
    ]
}

print("\n\nProject Information:")
print("-" * 60)
for customer_id, project_list in projects.items():
    print(f"{customer_id}:")
    for project in project_list:
        print(project)

# TODO 8: Calculate project costs
print("\n\nProject Cost Calculations:")
print("-" * 60)
for customer_id, project_list in projects.items():
    for project in project_list:
        cost = services[project["service"]] * project["hours"]
        print(f"{customer_id} - {project['name']}: ${cost}")

# TODO 9: Customer statistics using dictionary methods
print("\n\nCustomer Statistics:")
print("-" * 60)
print("Customer IDs:", list(customers.keys()))
print("Customer Companies:", [info["company_name"] for info in customers.values()])
print("Total Customers:", len(customers))

# TODO 10: Service usage analysis
service_counts = {}
for project_list in projects.values():
    for project in project_list:
        service = project["service"]
        if service in service_counts:
            service_counts[service] += 1
        else:
            service_counts[service] = 1

print("\n\nService Usage Analysis:")
print("-" * 60)
print(service_counts)

# TODO 11: Financial aggregations
all_projects = []
for project_list in projects.values():
    for project in project_list:
        all_projects.append(project)

total_hours = sum(project["hours"] for project in all_projects)
total_budget = sum(project["budget"] for project in all_projects)
avg_budget = total_budget / len(all_projects)
max_budget = max(project["budget"] for project in all_projects)
min_budget = min(project["budget"] for project in all_projects)

print("\n\nFinancial Summary:")
print("-" * 60)
print("Total Hours:", total_hours)
print("Total Budget:", total_budget)
print("Average Budget:", avg_budget)
print("Most Expensive Budget:", max_budget)
print("Least Expensive Budget:", min_budget)

# TODO 12: Customer summary report
print("\n\nCustomer Summary Report:")
print("-" * 60)
for customer_id, info in customers.items():
    customer_projects = projects.get(customer_id, [])
    project_count = len(customer_projects)
    hours_sum = sum(project["hours"] for project in customer_projects)
    budget_sum = sum(project["budget"] for project in customer_projects)

    print(f"Customer ID: {customer_id}")
    print(f"Company: {info['company_name']}")
    print(f"Projects: {project_count}")
    print(f"Total Hours: {hours_sum}")
    print(f"Total Budget: ${budget_sum}")
    print()

# TODO 13: Create rate adjustments using dictionary comprehension
adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}

print("\n\nAdjusted Service Rates (10% increase):")
print("-" * 60)
print(adjusted_rates)

# TODO 14: Filter customers using dictionary comprehension
active_customers = {customer_id: info for customer_id, info in customers.items() if customer_id in projects and len(projects[customer_id]) > 0}

print("\n\nActive Customers (with projects):")
print("-" * 60)
print(active_customers)

# TODO 15: Create project summaries using dictionary comprehension
customer_budgets = {customer_id: sum(project["budget"] for project in project_list) for customer_id, project_list in projects.items()}

print("\n\nCustomer Budget Totals:")
print("-" * 60)
print(customer_budgets)

# TODO 16: Service pricing tiers using dictionary comprehension
service_tiers = {
    service: "Premium" if rate >= 200 else "Standard" if rate >= 100 else "Basic"
    for service, rate in services.items()
}

print("\n\nService Pricing Tiers:")
print("-" * 60)
print(service_tiers)

# TODO 17: Customer validation function
def validate_customer(customer_dict):
    required_fields = ["company_name", "contact_person", "email", "phone"]
    for field in required_fields:
        if field not in customer_dict:
            return False
    return True

print("\n\nCustomer Validation:")
print("-" * 60)
for customer_id, info in customers.items():
    print(customer_id, validate_customer(info))

# TODO 18: Project status tracking with loops and conditionals
status_list = ["active", "completed", "pending", "active", "completed", "pending"]
index = 0

for project_list in projects.values():
    for project in project_list:
        project["status"] = status_list[index]
        index += 1

status_counts = {}
for project_list in projects.values():
    for project in project_list:
        status = project["status"]
        if status in status_counts:
            status_counts[status] += 1
        else:
            status_counts[status] = 1

print("\n\nProject Status Summary:")
print("-" * 60)
print(status_counts)

# TODO 19: Budget analysis function with aggregation
def analyze_customer_budgets(projects_dict):
    results = {}
    for customer_id, project_list in projects_dict.items():
        total = sum(project["budget"] for project in project_list)
        count = len(project_list)
        average = total / count if count > 0 else 0
        results[customer_id] = {
            "total": total,
            "average": average,
            "count": count
        }
    return results

print("\n\nDetailed Budget Analysis:")
print("-" * 60)
budget_analysis = analyze_customer_budgets(projects)
print(budget_analysis)

# TODO 20: Service recommendation system
def recommend_services(customer_id, customers, projects, services):
    if customer_id not in customers:
        return []

    used_services = []
    if customer_id in projects:
        for project in projects[customer_id]:
            used_services.append(project["service"])

    recommendations = []
    for service in services:
        if service not in used_services:
            recommendations.append(service)

    return recommendations

print("\n\nService Recommendations:")
print("-" * 60)
for customer_id in customers:
    print(customer_id, "recommended services:", recommend_services(customer_id, customers, projects, services))