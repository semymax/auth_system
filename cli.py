import click
from auth.database import init_db
from auth.service import register_user, authenticate_user

@click.group()
def cli():
    """ Basic authentication system """
    
@cli.command()
@click.argument("username")
@click.password_option()
def register(username, password):
    """ Register a new user """
    try:
        register_user(username, password)
        click.echo("User registered succesfully!")
    except ValueError as e:
        click.echo(f"Error: {e}")

@cli.command()
@click.argument("username")
@click.password_option(confirmation_prompt=False)
def login(username, password):
    """ Authenticate users """
    if authenticate_user(username, password):
        click.echo(f"User logged in")
    else:
        click.echo("Something went wrong")

def main():
    init_db()
    cli()

if __name__ == "__main__":
    main()
