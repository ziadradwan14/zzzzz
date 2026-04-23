
from flask import flash
from flask import Blueprint , render_template , redirect , url_for
from base.userLogin.forms import Login , Sign , ForgetPassword , ResetPassword , Profile
from base.models import User
from base import db , scrypt , mail , serializer
from base.client.account import Keys
from base.database.database import AccountDB
from flask_login import login_user , logout_user , current_user 
from flask_mail import Message

user = Blueprint( "user" , __name__ )

@user.route("/login" , methods = [ "GET" , "POST" ] )
def login():
    form = Login()
    if form.validate_on_submit() :
        EmailUser = form.EmailUser.data
        PasswordUser = form.PasswordUser.data
        remember = form.RememberMe.data
        user = User.query.filter_by(email=EmailUser).first()
        if user and scrypt.check_password_hash(user.password, PasswordUser):
            login_user(user, remember=remember)
            flash("تم تسجيل الدخول بنجاح" , "success")
            return redirect(url_for('main.home'))
        else:
            flash("كلمة المرور غير صحيحة" , "danger")
            return redirect(url_for('user.login'))
    return render_template( "login.html" , form=form)

@user.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('user.login'))

@user.route("/sign" , methods = [ "GET" , "POST" ] )
def sign():
    form = Sign()
    if form.validate_on_submit() :
        NameUser = form.NameUser.data
        EmailUser = form.EmailUser.data
        PasswordUser = form.PasswordUser.data
        keys = Keys()
        keys.CreateKeys()
        AccountDB().write([keys.__dict__])
        privateKey = str(keys.__dict__['PrivateKey'])
        publicKey = keys.__dict__['PublicKey']
        HashPassword = scrypt.generate_password_hash( PasswordUser ).decode('utf-8')
        user5 = User ( nameuser = NameUser , email = EmailUser , password = HashPassword , 
        privatekey = privateKey , publickey = publicKey ) 
        db.session.add(user5)
        db.session.commit()
        flash("تم تسجيل الحساب بنجاح" , "success")
        return redirect(url_for('user.login'))
    return render_template( "sign.html" , form=form)

@user.route("/forget-password" , methods = [ "GET" , "POST" ] )
def forget_password():
    form = ForgetPassword()
    if form.validate_on_submit() :
        EmailUser = form.EmailUser.data
        user = User.query.filter_by(email=EmailUser).first()
        if user :
            token = serializer.dumps(user.email, salt='password-reset')
            msg = Message('إعادة تعيين كلمة المرور', sender='ae9879026@gmail.com', recipients=[user.email])
            msg.body = f'انقر على الرابط لإعادة تعيين كلمة المرور: {url_for("user.reset_password", token=token, _external=True)}'
            mail.send(msg)
            flash("سنرسل رسالة إلى بريدك الإلكتروني","success")
            return redirect(url_for("user.forget_password"))
        else :
            flash("هذا البريد الإلكتروني غير موجود.","danger")
    return render_template( "forget-password.html" , form=form)

@user.route("/reset-password/<token>" , methods = [ "GET" , "POST" ] )
def reset_password(token):
    form = ResetPassword()
    try:
        email = serializer.loads(token, salt='password-reset', max_age=3600)
    except:
        flash("الرابط غير صالح أو منتهي الصلاحية", "danger")
        return redirect(url_for('user.forget_password'))
    if form.validate_on_submit() :
        user = User.query.filter_by(email=email).first()
        user.password = scrypt.generate_password_hash(form.PasswordUser.data).decode('utf-8')
        db.session.commit()
        flash("تم إعادة تعيين كلمة المرور بنجاح", "success")
        return redirect(url_for('user.login'))
    return render_template( "reset-password.html" , form=form)

@user.route("/profile" , methods=["GET","POST"])
def profile () :

    form = Profile()

    if form.validate_on_submit() :

        EmailUser = form.EmailUser.data

        # Check if the new email already exists (and modifying current_user not a random query)
        user = User.query.filter_by(email=EmailUser).first()

        if user and user.id != current_user.id:
            flash("هذا البريد الإلكتروني مسجل بالفعل.", "danger")
        else:
            current_user.email = EmailUser
            db.session.commit()
            flash("تم تحديث البيانات بنجاح.", "success")
            return redirect(url_for("user.profile"))


    return render_template("profile.html",form=form)