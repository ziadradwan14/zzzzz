from ssl import SSLErrorNumber
from wtforms import validators
from flask_wtf import FlaskForm
from wtforms import StringField , PasswordField , SubmitField , BooleanField
from wtforms.validators import DataRequired , Email , Length , EqualTo , ValidationError 
from base.models import User


class Login ( FlaskForm ) :
    EmailUser = StringField ( "Email" , validators = [ DataRequired () , Email () ] )
    PasswordUser = PasswordField ( "Password" , validators = [ DataRequired () , 
    Length ( min = 6 , max = 20 ) ] )
    RememberMe = BooleanField ( "Remember Me" )
    Submit = SubmitField ( "Login" )
    def validate_EmailUser ( self , EmailUser ) :
        user = User.query.filter_by(email=EmailUser.data).first()
        if not user:
            raise ValidationError("Email not exists")

class Sign ( FlaskForm ) :

    NameUser = StringField ( "Name" , validators = [ DataRequired () , Length ( min = 3 , max = 20 ) ] )
    EmailUser = StringField ( "Email" , validators = [ DataRequired () , Email () ] )
    PasswordUser = PasswordField ( "Password" , validators = [ DataRequired () , Length ( min = 6 , max = 20 ) ] )
    ConfirmPasswordUser = PasswordField ( "Confirm Password" , validators = [ DataRequired () , Length ( min = 6 , max = 20 ) , EqualTo ( "PasswordUser" ) ] )
    Submit = SubmitField ( "Sign" )

    def validate_EmailUser(self , EmailUser):
        user = User.query.filter_by(email=EmailUser.data).first()
        if user:
            raise ValidationError("Email already exists")
        
    def validate_NameUser(self , NameUser):
        user = User.query.filter_by(nameuser=NameUser.data).first()
        if user:
            raise ValidationError("Name already exists")

class ForgetPassword ( FlaskForm ) :
    EmailUser = StringField ( "Email" , validators = [ DataRequired () , Email () ] )
    Submit = SubmitField ( "Forget Password" )

class ResetPassword ( FlaskForm ) :
    PasswordUser = PasswordField ( "Password" , validators = [ DataRequired () , 
    Length ( min = 6 , max = 20 ) ] )
    ConfirmPasswordUser = PasswordField ( "Confirm Password" , validators = [ DataRequired () , 
    Length ( min = 6 , max = 20 ) , EqualTo ( "PasswordUser" ) ] )
    Submit = SubmitField ( "Reset Password" )

class Profile ( FlaskForm ) :

    EmailUser = StringField ( "Email" , validators = [ DataRequired() , Email() ] )

    Submit = SubmitField ( "تحديث")


