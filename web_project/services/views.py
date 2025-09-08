from django.shortcuts import render
from django.templatetags.static import static

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    services_list = [
        {
            'title': 'Web Development',
            'description': 'Custom websites and web applications tailored to your business needs.',
            'icon': 'fas fa-code'
        },
        {
            'title': 'Software Development',
            'description': 'Robust software solutions that streamline your business operations.',
            'icon': 'fas fa-laptop-code'
        },
        {
            'title': 'Business Process Automation',
            'description': 'Cut costs, reduce errors, and free up your team’s time with automation.',
            'icon': 'fas fa-file-invoice-dollar'
        },
        {
            'title': 'Automation Bots',
            'description': 'Selenium-based bots to automate repetitive tasks and workflows.',
            'icon': 'fas fa-robot'
        },
        {
            'title': 'Desktop Applications',
            'description': 'Cross-platform desktop applications for your specific requirements.',
            'icon': 'fas fa-desktop'
        },
        {
            'title': 'AI Automation',
            'description': 'Intelligent automation solutions powered by artificial intelligence.',
            'icon': 'fas fa-brain'
        }
    ]
    return render(request, 'services.html', {'services': services_list})

def contact(request):
    return render(request, 'contact.html')

def portfolio(request):
    projects = [
        {
            "title": "Connect Portal",
            # online image (dashboard/workspace)
            "img": "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80",
            "desc": "A fully responsive service management website with role-based access, service catalogs, real time tracking and performance dashboards.",
            "link": "https://connect.bkcprohub.com",
            "category": "web"
        },
        {
            "title": "Amazon B2C reporting Tool",
            # online image (analytics/spreadsheet)
            "img": static("images/portfolio/Amz-reporting.png"),
            "desc": "A web application that generates the Amazon B2C reports, reducing manual effort by 100%.",
            "link": "#",
            "category": "web"
        },
        {
            "title": "Business Management Suite",
            # kept an Unsplash image (business/team)
            "img": "https://images.unsplash.com/photo-1542744173-8e7e53415bb0?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            "desc": "Comprehensive business management software for SMEs with CRM, accounting, and inventory modules.",
            "link": "#",
            "category": "software"
        },
        {
            "title": "AI-Powered Invoice Automation",
            # online image (invoices / productivity)
            "img": static("images/portfolio/invoice-auto.png"),
            "desc": "AI-powered automation system for Invoice process that increased efficiency by 70%.",
            "link": "#",
            "category": "automation"
        },
        {
            "title": "Amazon B2C Bot",
            # online image (automation / robot / process)
            "img": static("images/portfolio/amz-b2c_bot.png"),
            "desc": "An automated Selenium bot that streamlines report ingestion by programmatically performing repetitive import steps, improving speed, accuracy, and scalability.",
            "link": "#",
            "category": "automation"
        },
    ]
    return render(request, "portfolio.html", {"projects": projects})