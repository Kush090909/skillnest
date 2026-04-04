#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py makemigrations users
python manage.py makemigrations courses
python manage.py makemigrations enrollments
python manage.py migrate --run-syncdb

python manage.py shell -c "
from users.models import User
from courses.models import Course

# Create admin
if not User.objects.filter(username='admin').exists():
    u = User.objects.create_superuser('admin', 'admin@skillnest.com', 'Admin@1234')
    u.role = 'admin'
    u.save()
    print('Admin created!')
else:
    u = User.objects.get(username='admin')
    print('Admin already exists')

# Create courses
if Course.objects.count() == 0:
    courses = [
        {
            'title': 'Python for Beginners',
            'description': 'Master Python from scratch with real world projects and hands-on exercises',
            'instructor': 'Rahul Sharma',
            'duration': '4 weeks',
            'price': 499,
            'image_url': 'https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=400&fit=crop'
        },
        {
            'title': 'Web Development Bootcamp',
            'description': 'Build modern responsive websites using HTML CSS JavaScript and React',
            'instructor': 'Priya Singh',
            'duration': '8 weeks',
            'price': 799,
            'image_url': 'https://images.unsplash.com/photo-1547658719-da2b51169166?w=800&h=400&fit=crop'
        },
        {
            'title': 'Data Science Fundamentals',
            'description': 'Learn data analysis visualization and machine learning basics with Python',
            'instructor': 'Amit Kumar',
            'duration': '6 weeks',
            'price': 999,
            'image_url': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=800&h=400&fit=crop'
        },
        {
            'title': 'UI/UX Design Masterclass',
            'description': 'Design beautiful user interfaces and create amazing user experiences',
            'instructor': 'Sneha Patel',
            'duration': '5 weeks',
            'price': 699,
            'image_url': 'https://images.unsplash.com/photo-1561070791-2526d30994b5?w=800&h=400&fit=crop'
        },
        {
            'title': 'Mobile App Development',
            'description': 'Build iOS and Android apps using React Native from scratch',
            'instructor': 'Vikram Mehta',
            'duration': '10 weeks',
            'price': 1299,
            'image_url': 'https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?w=800&h=400&fit=crop'
        },
        {
            'title': 'Machine Learning A-Z',
            'description': 'Complete machine learning course with Python scikit-learn and TensorFlow',
            'instructor': 'Dr. Anjali Gupta',
            'duration': '12 weeks',
            'price': 1499,
            'image_url': 'https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?w=800&h=400&fit=crop'
        },
        {
            'title': 'Cybersecurity Essentials',
            'description': 'Learn ethical hacking network security and how to protect systems from attacks',
            'instructor': 'Rohit Verma',
            'duration': '6 weeks',
            'price': 899,
            'image_url': 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800&h=400&fit=crop'
        },
        {
            'title': 'Cloud Computing with AWS',
            'description': 'Master Amazon Web Services EC2 S3 Lambda and deploy real applications',
            'instructor': 'Neha Joshi',
            'duration': '8 weeks',
            'price': 1199,
            'image_url': 'https://images.unsplash.com/photo-1544197150-b99a580bb7a8?w=800&h=400&fit=crop'
        },
        {
            'title': 'Digital Marketing',
            'description': 'Learn SEO social media marketing content strategy and paid advertising',
            'instructor': 'Kavya Reddy',
            'duration': '4 weeks',
            'price': 599,
            'image_url': 'https://images.unsplash.com/photo-1432888622747-4eb9a8efeb07?w=800&h=400&fit=crop'
        },
        {
            'title': 'Graphic Design with Figma',
            'description': 'Create stunning designs logos and brand identities using Figma',
            'instructor': 'Arjun Nair',
            'duration': '5 weeks',
            'price': 649,
            'image_url': 'https://images.unsplash.com/photo-1558655146-364adaf1fcc9?w=800&h=400&fit=crop'
        },
    ]

    for c in courses:
        Course.objects.create(created_by=u, **c)
    print('10 courses created!')
else:
    print('Courses already exist')
"