# Portal de Eventos Culturais

Projeto acadêmico em Django baseado no enunciado do Projeto Integrador. Inclui catálogo público, cadastro/login, inscrições, área do Organizador, upload de imagem, sessão e cookie.

## 1. Preparar o ambiente

Recomendado: Python 3.11 ou superior.

```bash
python -m venv venv
```

Windows:
```bash
venv\\Scripts\\activate
```

Linux/macOS:
```bash
source venv/bin/activate
```

Instale as dependências e prepare o banco:

```bash
pip install -r requirements.txt
python manage.py makemigrations eventos
python manage.py migrate
python manage.py createsuperuser
python manage.py setup_organizador
python manage.py runserver
```

Acesse http://127.0.0.1:8000/

## 2. Criar um Organizador

1. Entre no Django Admin em `/admin/` com o superusuário.
2. Crie um usuário normal em **Usuários**.
3. Execute no terminal `python manage.py setup_organizador` para garantir o grupo e as permissões.
4. No Admin, abra o usuário desejado e marque o grupo **Organizador** (ou execute `python manage.py promover_organizador NOME_DE_USUARIO`).

O grupo Organizador recebe as permissões de adicionar, alterar e excluir Evento. O painel e cada operação também verificam as permissões do usuário.

## 3. Teste do sistema

- Visitante: abra Home e Eventos sem entrar.
- Participante: crie uma conta em `/contas/cadastro/`, entre e inscreva-se em uma sessão.
- Minhas inscrições: `/minhas-inscricoes/`; a consulta usa o usuário autenticado.
- Organizador: entre com usuário que pertença ao grupo e tenha as permissões.
- Administrador: `/admin/`.

Não há usuários ou senhas prontos no projeto. Crie-os localmente para não compartilhar credenciais.

## 4. Funcionalidades implementadas

- Models `Evento`, `Sessao` e `Inscricao`, relacionados ao `User` do Django.
- Restrição única para impedir inscrição repetida na mesma sessão.
- Admin personalizado com colunas, filtros e busca.
- Home, catálogo e detalhe alimentados pelo banco.
- Cadastro com validação e login automático; login e logout por POST.
- Painel e CRUD de Evento com permissões, confirmação de exclusão por POST.
- Inscrição por POST com CSRF e `request.user`.
- Minhas inscrições filtradas pelo usuário atual e estado vazio.
- Upload opcional de imagem.
- Último evento visitado guardado na sessão e mostrado na Home.
- Cookie simples de preferência de categoria (não guarda dados sensíveis).

## 5. Sessão e cookie

A sessão guarda apenas o identificador do último evento consultado para apresentar um atalho na Home. O cookie `categoria_preferida` guarda uma categoria escolhida pelo visitante. Nenhum dado sensível ou senha é armazenado nele.

## 6. Observação

Este é um ponto de partida funcional para estudo. Após extrair o ZIP, execute os comandos acima, teste os fluxos e personalize textos, cores e dados de exemplo. O banco SQLite é criado localmente e não acompanha a entrega.
