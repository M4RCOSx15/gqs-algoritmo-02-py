import secrets
senha1=secrets.token_hex(5)
senha2=secrets.token_urlsafe(5)
senhacompleta =senha1+senha2
print(senhacompleta)

print("----------------")
print(senha1)
print(senha2)
print("----------------")
 