from app.handlers import contact, feedback, menu, quiz

routers = [menu.router, quiz.router, contact.router, feedback.router]
