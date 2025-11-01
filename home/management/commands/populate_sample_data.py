import os
from django.core.management.base import BaseCommand
from django.core.files import File
from home.models import Testimonial, ServiceHighlight, CompanyStat
from services.models import SoftwareService, HardwareService
from products.models import Category, Product
from gallery.models import GalleryCategory, GalleryImage
from contact.models import ContactSubmission
from booking.models import BookingRequest

class Command(BaseCommand):
    help = 'Populates the database with sample data for Dtech Software Solutions'

    def handle(self, *args, **options):
        self.stdout.write('Starting to populate database with sample data...')
        
        # Clear existing data (optional - comment out if you want to keep existing data)
        self.clear_existing_data()
        
        # Create sample data
        self.create_company_stats()
        self.create_service_highlights()
        self.create_testimonials()
        self.create_software_services()
        self.create_hardware_services()
        self.create_categories()
        self.create_products()
        self.create_gallery_categories()
        self.create_gallery_images()
        
        self.stdout.write(
            self.style.SUCCESS(
                'Successfully populated database with sample data! '
                'You can now access the website at http://127.0.0.1:8000/'
            )
        )

    def clear_existing_data(self):
        """Clear existing sample data (optional)"""
        self.stdout.write('Clearing existing sample data...')
        CompanyStat.objects.all().delete()
        ServiceHighlight.objects.all().delete()
        Testimonial.objects.all().delete()
        SoftwareService.objects.all().delete()
        HardwareService.objects.all().delete()
        Category.objects.all().delete()
        Product.objects.all().delete()
        GalleryCategory.objects.all().delete()
        GalleryImage.objects.all().delete()

    def create_company_stats(self):
        """Create company statistics"""
        self.stdout.write('Creating company statistics...')
        
        stats_data = [
            {'stat_number': '500+', 'stat_label': 'Projects Completed', 'icon': 'fas fa-check-circle'},
            {'stat_number': '250+', 'stat_label': 'Happy Clients', 'icon': 'fas fa-smile'},
            {'stat_number': '24/7', 'stat_label': 'Support Available', 'icon': 'fas fa-headset'},
            {'stat_number': '15+', 'stat_label': 'Years Experience', 'icon': 'fas fa-award'},
        ]
        
        for stat in stats_data:
            CompanyStat.objects.create(**stat)

    def create_service_highlights(self):
        """Create service highlights for homepage"""
        self.stdout.write('Creating service highlights...')
        
        highlights_data = [
            {
                'title': 'Software Installation',
                'description': 'Professional installation of all major software applications',
                'icon': 'fas fa-download',
                'link': '/services/software/',
                'color': 'primary'
            },
            {
                'title': 'Hardware Repair',
                'description': 'Expert repair services for laptops and desktops',
                'icon': 'fas fa-tools',
                'link': '/services/hardware/',
                'color': 'warning'
            },
            {
                'title': 'IT Consultation',
                'description': 'Professional advice for your technology needs',
                'icon': 'fas fa-headset',
                'link': '/contact/',
                'color': 'success'
            },
            {
                'title': 'Product Sales',
                'description': 'Quality IT equipment at competitive prices',
                'icon': 'fas fa-laptop',
                'link': '/products/',
                'color': 'info'
            },
        ]
        
        for highlight in highlights_data:
            ServiceHighlight.objects.create(**highlight)

    def create_testimonials(self):
        """Create customer testimonials"""
        self.stdout.write('Creating testimonials...')
        
        testimonials_data = [
            {
                'name': 'John Smith',
                'position': 'Business Owner',
                'company': 'Smith & Co.',
                'content': 'Dtech Solutions completely transformed our IT infrastructure. Their support is fast and reliable! We\'ve been working with them for over 2 years.',
                'rating': 5,
                'is_featured': True
            },
            {
                'name': 'Sarah Johnson',
                'position': 'School Principal',
                'company': 'Greenwood High',
                'content': 'Excellent service for our school\'s computer lab. The technicians are knowledgeable and professional. Highly recommended!',
                'rating': 5,
                'is_featured': True
            },
            {
                'name': 'Mike Davis',
                'position': 'Graphic Designer',
                'company': 'Creative Studio',
                'content': 'Quick and efficient software installation. My Adobe Creative Suite works perfectly now! Great customer service.',
                'rating': 4,
                'is_featured': True
            },
            {
                'name': 'Lisa Wang',
                'position': 'Office Manager',
                'company': 'TechCorp Inc.',
                'content': 'They handled our office network setup perfectly. Minimal downtime and excellent follow-up support.',
                'rating': 5,
                'is_featured': False
            },
            {
                'name': 'David Brown',
                'position': 'Student',
                'company': 'University',
                'content': 'Affordable laptop repair service. Fixed my screen quickly and at a reasonable price.',
                'rating': 4,
                'is_featured': False
            },
        ]
        
        for testimonial in testimonials_data:
            Testimonial.objects.create(**testimonial)

    def create_software_services(self):
        """Create software services"""
        self.stdout.write('Creating software services...')
        
        software_services_data = [
            {
                'name': 'Windows Installation & Setup',
                'category': 'installation',
                'description': 'Complete Windows OS installation with driver setup and essential software',
                'price': 49.99,
                'duration': '1-2 hours',
                'icon': 'fas fa-windows'
            },
            {
                'name': 'macOS Setup',
                'category': 'installation',
                'description': 'Professional macOS installation and configuration',
                'price': 59.99,
                'duration': '1-2 hours',
                'icon': 'fab fa-apple'
            },
            {
                'name': 'Antivirus Installation',
                'category': 'security',
                'description': 'Professional antivirus software installation and configuration',
                'price': 29.99,
                'duration': '30-45 minutes',
                'icon': 'fas fa-shield-alt'
            },
            {
                'name': 'Firewall Setup',
                'category': 'security',
                'description': 'Advanced firewall configuration and network security',
                'price': 79.99,
                'duration': '1-2 hours',
                'icon': 'fas fa-fire'
            },
            {
                'name': 'Microsoft Office Setup',
                'category': 'academic',
                'description': 'Full Microsoft Office installation and activation',
                'price': 39.99,
                'duration': '1 hour',
                'icon': 'fas fa-file-word'
            },
            {
                'name': 'Academic Software Setup',
                'category': 'academic',
                'description': 'Installation of educational and research software',
                'price': 44.99,
                'duration': '1-2 hours',
                'icon': 'fas fa-graduation-cap'
            },
            {
                'name': 'Adobe Creative Suite',
                'category': 'design',
                'description': 'Adobe Photoshop, Illustrator, and creative tools installation',
                'price': 59.99,
                'duration': '1-2 hours',
                'icon': 'fas fa-palette'
            },
            {
                'name': 'Video Editing Software',
                'category': 'design',
                'description': 'Professional video editing software setup',
                'price': 49.99,
                'duration': '1 hour',
                'icon': 'fas fa-video'
            },
            {
                'name': 'System Optimization',
                'category': 'troubleshooting',
                'description': 'Complete system cleanup and performance optimization',
                'price': 44.99,
                'duration': '1-2 hours',
                'icon': 'fas fa-tachometer-alt'
            },
            {
                'name': 'Virus Removal',
                'category': 'troubleshooting',
                'description': 'Comprehensive virus and malware removal',
                'price': 69.99,
                'duration': '2-3 hours',
                'icon': 'fas fa-bug'
            },
        ]
        
        for service in software_services_data:
            SoftwareService.objects.create(**service)

    def create_hardware_services(self):
        """Create hardware services"""
        self.stdout.write('Creating hardware services...')
        
        hardware_services_data = [
            {
                'name': 'Laptop Screen Replacement',
                'service_type': 'repair',
                'description': 'Professional laptop screen replacement with warranty',
                'price_range': '$80 - $200',
                'duration': '1-2 hours',
            },
            {
                'name': 'Keyboard Replacement',
                'service_type': 'repair',
                'description': 'Laptop keyboard repair and replacement',
                'price_range': '$50 - $120',
                'duration': '1 hour',
            },
            {
                'name': 'Motherboard Repair',
                'service_type': 'repair',
                'description': 'Expert motherboard diagnostics and repair',
                'price_range': '$150 - $400',
                'duration': '2-4 hours',
            },
            {
                'name': 'Power Jack Repair',
                'service_type': 'repair',
                'description': 'DC power jack replacement and repair',
                'price_range': '$60 - $150',
                'duration': '1-2 hours',
            },
            {
                'name': 'RAM Upgrade',
                'service_type': 'upgrade',
                'description': 'Memory upgrade for improved performance',
                'price_range': '$50 - $150',
                'duration': '30-45 minutes',
            },
            {
                'name': 'SSD Upgrade',
                'service_type': 'upgrade',
                'description': 'Replace HDD with fast SSD storage',
                'price_range': '$100 - $300',
                'duration': '1-2 hours',
            },
            {
                'name': 'Battery Replacement',
                'service_type': 'upgrade',
                'description': 'Laptop battery replacement',
                'price_range': '$80 - $180',
                'duration': '30 minutes',
            },
            {
                'name': 'Complete Diagnostic',
                'service_type': 'diagnostic',
                'description': 'Comprehensive hardware testing',
                'price_range': '$29.99',
                'duration': '1 hour',
            },
            {
                'name': 'Data Recovery',
                'service_type': 'diagnostic',
                'description': 'Professional data recovery services',
                'price_range': '$100 - $500',
                'duration': '2-6 hours',
            },
            {
                'name': 'Cleaning & Maintenance',
                'service_type': 'diagnostic',
                'description': 'Deep cleaning and preventive maintenance',
                'price_range': '$49.99',
                'duration': '1 hour',
            },
        ]
        
        for service in hardware_services_data:
            HardwareService.objects.create(**service)

    def create_categories(self):
        """Create product categories"""
        self.stdout.write('Creating product categories...')
        
        categories_data = [
            {'name': 'Laptops', 'slug': 'laptops', 'description': 'Various laptop models for different needs'},
            {'name': 'Desktops', 'slug': 'desktops', 'description': 'Desktop computers and workstations'},
            {'name': 'Accessories', 'slug': 'accessories', 'description': 'Computer peripherals and accessories'},
            {'name': 'Software', 'slug': 'software', 'description': 'Licensed software products'},
            {'name': 'Components', 'slug': 'components', 'description': 'Computer parts and components'},
        ]
        
        for category in categories_data:
            Category.objects.create(**category)

    def create_products(self):
        """Create sample products"""
        self.stdout.write('Creating products...')
        
        # Get categories
        laptops_category = Category.objects.get(slug='laptops')
        desktops_category = Category.objects.get(slug='desktops')
        software_category = Category.objects.get(slug='software')
        accessories_category = Category.objects.get(slug='accessories')
        
        products_data = [
            {
                'name': 'Dell Inspiron 15',
                'product_type': 'hardware',
                'category': laptops_category,
                'description': 'Powerful laptop for business and personal use with Intel i5 processor',
                'price': 799.99,
                'specifications': '15.6" FHD Display, Intel i5-1135G7, 8GB RAM, 512GB SSD, Windows 11',
                'in_stock': True
            },
            {
                'name': 'HP Pavilion 14',
                'product_type': 'hardware',
                'category': laptops_category,
                'description': 'Sleek and portable laptop for students and professionals',
                'price': 649.99,
                'specifications': '14" HD Display, AMD Ryzen 5, 8GB RAM, 256GB SSD, Windows 11',
                'in_stock': True
            },
            {
                'name': 'Lenovo ThinkPad',
                'product_type': 'hardware',
                'category': laptops_category,
                'description': 'Business laptop with excellent build quality and performance',
                'price': 899.99,
                'specifications': '14" FHD Display, Intel i7, 16GB RAM, 512GB SSD, Windows 11 Pro',
                'in_stock': True
            },
            {
                'name': 'Gaming Desktop PC',
                'product_type': 'hardware',
                'category': desktops_category,
                'description': 'High-performance gaming PC with dedicated graphics',
                'price': 1299.99,
                'specifications': 'Intel i7, RTX 3060, 16GB RAM, 1TB SSD, 2TB HDD, Windows 11',
                'in_stock': True
            },
            {
                'name': 'Office Workstation',
                'product_type': 'hardware',
                'category': desktops_category,
                'description': 'Reliable desktop for office and business use',
                'price': 599.99,
                'specifications': 'Intel i5, 8GB RAM, 256GB SSD, Windows 11 Pro',
                'in_stock': True
            },
            {
                'name': 'Microsoft Office 2021',
                'product_type': 'software',
                'category': software_category,
                'description': 'Complete office suite with Word, Excel, PowerPoint',
                'price': 149.99,
                'specifications': 'Lifetime license, 1 PC, Download version',
                'in_stock': True
            },
            {
                'name': 'Windows 11 Pro',
                'product_type': 'software',
                'category': software_category,
                'description': 'Professional Windows operating system license',
                'price': 199.99,
                'specifications': 'Full license, digital download',
                'in_stock': True
            },
            {
                'name': 'Antivirus Pro',
                'product_type': 'software',
                'category': software_category,
                'description': 'Comprehensive antivirus protection for 1 year',
                'price': 49.99,
                'specifications': '1-year subscription, 3 devices protection',
                'in_stock': True
            },
            {
                'name': 'Wireless Mouse',
                'product_type': 'accessory',
                'category': accessories_category,
                'description': 'Ergonomic wireless mouse with long battery life',
                'price': 24.99,
                'specifications': '2.4GHz wireless, 1600 DPI, 12 months battery life',
                'in_stock': True
            },
            {
                'name': 'Mechanical Keyboard',
                'product_type': 'accessory',
                'category': accessories_category,
                'description': 'Gaming mechanical keyboard with RGB lighting',
                'price': 89.99,
                'specifications': 'Blue mechanical switches, RGB backlight, anti-ghosting',
                'in_stock': True
            },
        ]
        
        for product in products_data:
            Product.objects.create(**product)

    def create_gallery_categories(self):
        """Create gallery categories"""
        self.stdout.write('Creating gallery categories...')
        
        categories_data = [
            {'name': 'Laptop Repairs', 'slug': 'laptop-repairs', 'description': 'Before and after laptop repair projects'},
            {'name': 'Desktop Setups', 'slug': 'desktop-setups', 'description': 'Computer setup and installation projects'},
            {'name': 'Software Projects', 'slug': 'software-projects', 'description': 'Software installation and configuration work'},
            {'name': 'Network Setup', 'slug': 'network-setup', 'description': 'Office network installation projects'},
            {'name': 'Data Recovery', 'slug': 'data-recovery', 'description': 'Successful data recovery case studies'},
        ]
        
        for category in categories_data:
            GalleryCategory.objects.create(**category)

    def create_gallery_images(self):
        """Create gallery images (without actual image files)"""
        self.stdout.write('Creating gallery images...')
        
        # Get categories
        laptop_repairs = GalleryCategory.objects.get(slug='laptop-repairs')
        desktop_setups = GalleryCategory.objects.get(slug='desktop-setups')
        software_projects = GalleryCategory.objects.get(slug='software-projects')
        network_setup = GalleryCategory.objects.get(slug='network-setup')
        data_recovery = GalleryCategory.objects.get(slug='data-recovery')
        
        gallery_images_data = [
            {
                'title': 'MacBook Screen Repair',
                'description': 'Complete screen replacement on MacBook Pro 2020 - customer very satisfied with the result',
                'category': laptop_repairs,
                'image_type': 'before_after',
                'is_featured': True
            },
            {
                'title': 'Office Network Setup',
                'description': 'Complete office network installation for 50 users with cable management',
                'category': network_setup,
                'image_type': 'setup',
                'is_featured': True
            },
            {
                'title': 'Gaming PC Build',
                'description': 'Custom gaming PC build with liquid cooling and RGB lighting',
                'category': desktop_setups,
                'image_type': 'setup',
                'is_featured': True
            },
            {
                'title': 'Virus Removal Success',
                'description': 'Complete system recovery after severe virus infection - all data preserved',
                'category': software_projects,
                'image_type': 'software',
                'is_featured': True
            },
            {
                'title': 'Data Recovery - Failed HDD',
                'description': 'Successful data recovery from physically damaged hard drive - 98% data recovered',
                'category': data_recovery,
                'image_type': 'hardware',
                'is_featured': True
            },
            {
                'title': 'Laptop Liquid Damage Repair',
                'description': 'Complete repair of water-damaged laptop - motherboard cleaning and component replacement',
                'category': laptop_repairs,
                'image_type': 'repair',
                'is_featured': False
            },
            {
                'title': 'Small Business Server Setup',
                'description': 'Server setup for small business with backup solution and remote access',
                'category': network_setup,
                'image_type': 'setup',
                'is_featured': False
            },
        ]
        
        for image_data in gallery_images_data:
            GalleryImage.objects.create(**image_data)