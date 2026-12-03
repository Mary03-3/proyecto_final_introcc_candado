# Primeros auxilios de git

Este manual es para el momento en que git responde algo rojo y no saben qué hacer. Busquen aquí el mensaje que les salió. Para encontrarlo rápido, copien una frase del error y búsquenla en esta página con Ctrl+F (Cmd+F en Mac).

Cada entrada tiene tres partes: **lo que ven**, **qué pasó** y **qué hacer**. Los mensajes están copiados tal como los escribe git, en inglés. Donde dice `MUNDO`, va el nombre de su mundo; donde dice `USUARIO`, el usuario de GitHub de quien hizo el fork.

---

## Antes de tocar nada: los cuatro comandos que dicen dónde están

Cuando algo sale mal, la mitad de las veces el problema es que están en otra carpeta o en otro estado del que creen. Estos cuatro comandos no cambian nada y lo dicen todo:

```bash
pwd                    # en qué carpeta están
git status             # qué cambió y en qué estado está el repositorio
git remote -v          # a qué repositorios está conectado
git log --oneline -5   # los últimos cinco commits
```

Si van a pedir ayuda al profesor o a un compañero, copien la salida de estos cuatro. Con eso se resuelve casi todo sin adivinar.

---

## Índice

**Al clonar y configurar**
1. [`fatal: not a git repository`](#1-fatal-not-a-git-repository)
2. [`cd: no such file or directory`](#2-la-carpeta-no-existe)
3. [`fatal: destination path ... already exists`](#3-fatal-destination-path--already-exists)
4. [`fatal: repository ... not found`](#4-repository-not-found)
5. [`error: remote curso already exists.`](#5-error-remote-curso-already-exists)
6. [`Author identity unknown`](#6-author-identity-unknown)

**Al traer cambios (`git pull`)**
7. [`fatal: 'curso' does not appear to be a git repository`](#7-fatal-curso-does-not-appear-to-be-a-git-repository)
8. [`fatal: Need to specify how to reconcile divergent branches.`](#8-fatal-need-to-specify-how-to-reconcile-divergent-branches)
9. [`error: Your local changes ... would be overwritten by merge`](#9-error-your-local-changes--would-be-overwritten-by-merge)
10. [`CONFLICT ... Merge conflict in ...`](#10-conflict--merge-conflict-in-)
11. [Se abrió una pantalla rara con `Merge branch 'main'`](#11-se-abrió-una-pantalla-rara-con-merge-branch-main)
12. [`fatal: refusing to merge unrelated histories`](#12-fatal-refusing-to-merge-unrelated-histories)
13. [`There is no tracking information for the current branch.`](#13-there-is-no-tracking-information-for-the-current-branch)

**Al guardar (`git add`, `git commit`)**
14. [`nothing to commit, working tree clean`](#14-nothing-to-commit-working-tree-clean)
15. [`warning: ... LF will be replaced by CRLF`](#15-warning--lf-will-be-replaced-by-crlf)
16. [`warning: adding embedded git repository`](#16-warning-adding-embedded-git-repository)
17. [`fatal: Unable to create '.../.git/index.lock': File exists.`](#17-fatal-unable-to-create-gitindexlock-file-exists)

**Al subir (`git push`)**
18. [`Your branch is ahead of 'origin/main' by 1 commit.`](#18-your-branch-is-ahead-of-originmain)
19. [`! [rejected] main -> main (fetch first)`](#19--rejected-main---main-fetch-first)
20. [`fatal: Authentication failed`](#20-fatal-authentication-failed)
21. [`The requested URL returned error: 403`](#21-the-requested-url-returned-error-403)
22. [`error: src refspec main does not match any`](#22-error-src-refspec-main-does-not-match-any)

**Para deshacer cosas**
23. [Cambié un archivo y quiero dejarlo como estaba](#23-cambié-un-archivo-y-quiero-dejarlo-como-estaba)
24. [Borré un archivo sin querer](#24-borré-un-archivo-sin-querer)
25. [Agregué con `git add` algo que no debía](#25-agregué-con-git-add-algo-que-no-debía)
26. [Hice un commit equivocado y todavía no lo subí](#26-hice-un-commit-equivocado-y-todavía-no-lo-subí)
27. [Hice un commit equivocado y ya lo subí](#27-hice-un-commit-equivocado-y-ya-lo-subí)

**Otros**
28. [`You are in 'detached HEAD' state.`](#28-you-are-in-detached-head-state)
29. [La pantalla se queda quieta con `:` o `(END)` abajo](#29-la-pantalla-se-queda-quieta-con--o-end-abajo)
30. [En Windows, el archivo se llama `EQUIPO.md.txt`](#30-en-windows-el-archivo-se-llama-equipomdtxt)
31. [Trabajamos con ramas y pull requests](#31-trabajamos-con-ramas-y-pull-requests)

**Si nada de lo anterior sirvió:** [el rescate](#el-rescate-cuando-nada-funciona).

---

## Al clonar y configurar

### 1. `fatal: not a git repository`

**Lo que ven**
```
fatal: not a git repository (or any of the parent directories): .git
```

**Qué pasó.** Están en una carpeta que no es su repositorio. Git busca una carpeta oculta llamada `.git` en la carpeta actual y en las de arriba, y no la encontró.

**Qué hacer.** Miren dónde están y qué carpetas hay:

```bash
pwd
ls
```

Entren a la carpeta de su repositorio. Se llama igual que el repositorio del equipo en GitHub, por ejemplo `proyecto_final_introcc_bodega`. Escriban `cd proyecto` y opriman la tecla Tab: la terminal completa el nombre.

### 2. La carpeta no existe

**Lo que ven.** En Mac:
```
cd: no such file or directory: proyecto_final_introcc
```
En Windows (PowerShell), un bloque rojo que empieza así:
```
cd : No se encuentra la ruta de acceso '...\proyecto_final_introcc' porque no existe.
```

**Qué pasó.** La carpeta tiene otro nombre. Cuando hacen `git clone`, la carpeta que se crea se llama igual que el repositorio, con mayúsculas, puntos y todo.

**Qué hacer.** `ls` para ver el nombre exacto, y `cd` a ese nombre. Si el `ls` no muestra ninguna carpeta del proyecto, el `git clone` falló antes: suban en la terminal y lean qué respondió.

### 3. `fatal: destination path ... already exists`

**Lo que ven**
```
fatal: destination path 'proyecto_final_introcc_MUNDO' already exists and is not an empty directory.
```

**Qué pasó.** Ya habían clonado el repositorio en esa carpeta. Git no clona encima de una carpeta con cosas.

**Qué hacer.** No hace falta clonar otra vez. Entren con `cd proyecto_final_introcc_MUNDO` y traigan lo nuevo con `git pull`. Si de verdad quieren una copia nueva, lean [el rescate](#el-rescate-cuando-nada-funciona).

### 4. Repository not found

**Lo que ven**
```
remote: Repository not found.
fatal: repository 'https://github.com/USUARIO/proyecto_final_introcc_MUNDO.git/' not found
```

**Qué pasó.** La dirección está mal escrita, o el repositorio es privado y su usuario no tiene permiso.

**Qué hacer.** Abran la página del repositorio del equipo en el navegador, copien la dirección de la barra y agréguenle `.git` al final. Si el repositorio aparece en el navegador y el clon sigue fallando, quien hizo el fork debe invitarlos como colaboradores (Guía 0, paso 3).

### 5. `error: remote curso already exists.`

**Lo que ven**
```
error: remote curso already exists.
```

**Qué pasó.** Ya habían conectado el repositorio del curso. No es un error de verdad.

**Qué hacer.** Nada. Comprueben con `git remote -v` que `curso` apunta a `https://github.com/cmorregof/proyecto_final_introcc.git`. Si apunta a otra dirección, corríjanla:

```bash
git remote set-url curso https://github.com/cmorregof/proyecto_final_introcc.git
```

### 6. `Author identity unknown`

**Lo que ven**
```
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.
```

**Qué pasó.** Git no sabe quién está haciendo el commit, y sin eso no guarda nada.

**Qué hacer.** Corran las dos líneas con su correo de GitHub y su nombre, y repitan el commit:

```bash
git config --global user.email "su_correo@unal.edu.co"
git config --global user.name "Nombre Apellido"
```

En un computador de la universidad que usan varias personas, quiten `--global`: así el nombre queda solo en ese repositorio.

---

## Al traer cambios (`git pull`)

### 7. `fatal: 'curso' does not appear to be a git repository`

**Lo que ven**
```
fatal: 'curso' does not appear to be a git repository
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
```

**Qué pasó.** Ese computador no tiene conectado el repositorio del curso, o el nombre está mal escrito (`cursso`, `Curso`).

**Qué hacer.** Miren con `git remote -v`. Si `curso` no aparece, agréguenlo:

```bash
git remote add curso https://github.com/cmorregof/proyecto_final_introcc.git
git config pull.rebase false
```

Cada integrante lo hace una vez en su propio computador; no viaja con el `git pull`.

### 8. `fatal: Need to specify how to reconcile divergent branches.`

**Lo que ven**
```
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint:
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
...
fatal: Need to specify how to reconcile divergent branches.
```

**Qué pasó.** Ustedes tienen commits que GitHub no tiene, y GitHub tiene commits que ustedes no tienen. Git necesita saber cómo juntarlos, y en ese computador nadie se lo dijo.

**Qué hacer.** La primera de las tres opciones, que es la del curso, y repetir el `pull`:

```bash
git config pull.rebase false
git pull --no-edit
```

### 9. `error: Your local changes ... would be overwritten by merge`

**Lo que ven**
```
error: Your local changes to the following files would be overwritten by merge:
	equipo/correr.py
Please commit your changes or stash them before you merge.
Aborting
```

**Qué pasó.** Cambiaron un archivo sin guardarlo en un commit, y lo que viene de GitHub cambia ese mismo archivo. Git no trae nada para no borrarles el trabajo.

**Qué hacer.** Depende de si quieren conservar su cambio.

Si lo quieren conservar, guárdenlo primero y después traigan:

```bash
git add equipo
git commit -m "Lo que estaba haciendo"
git pull --no-edit
```

Si no lo quieren (por ejemplo, era un archivo fuera de `equipo/` que tocaron sin querer), devuélvanlo a como estaba y traigan:

```bash
git restore equipo/correr.py
git pull --no-edit
```

Si el archivo de la lista está fuera de `equipo/`, casi siempre es la segunda opción.

### 10. `CONFLICT ... Merge conflict in ...`

**Lo que ven**
```
Auto-merging equipo/reglas.txt
CONFLICT (add/add): Merge conflict in equipo/reglas.txt
Automatic merge failed; fix conflicts and then commit the result.
```
Lo que va entre paréntesis puede cambiar (`content`, `add/add`, `modify/delete`). El archivo, al abrirlo, tiene marcas como estas:
```
<<<<<<< HEAD
Regla 1. Si hay brisa, entonces hay un pozo cerca.
=======
Regla 1. Si no hay brisa, entonces las vecinas son seguras.
>>>>>>> 2b62b5bfd10e4e18fe25007ca08baabeb570364b
```

**Qué pasó.** Dos personas cambiaron las mismas líneas del mismo archivo. Git no sabe cuál versión vale y deja las dos en el archivo para que ustedes decidan. Lo de arriba (`HEAD`) es lo suyo; lo de abajo es lo que llegó de GitHub.

**Qué hacer.** Hay dos caminos.

*Resolverlo.* Abran el archivo en su editor y déjenlo como debe quedar: una versión, la otra o una mezcla. Borren las tres líneas de marcas (`<<<<<<<`, `=======` y `>>>>>>>`). Después:

```bash
git add equipo/reglas.txt
git commit --no-edit
git push
```

Antes del `add`, corran el programa (`python3 equipo/correr.py tabla`) para comprobar que el archivo quedó bien: un `=======` olvidado en un `.py` produce un `SyntaxError`.

*Echarse para atrás.* Si no saben cómo debe quedar, deshagan el intento y hablen con su compañero:

```bash
git merge --abort
```

Eso deja todo como estaba antes del `pull`.

**Si el conflicto es en un archivo fuera de `equipo/`**, ustedes cambiaron algo que es del curso. Quédense con la versión del curso:

```bash
git checkout --theirs NOMBRE_DEL_ARCHIVO
git add NOMBRE_DEL_ARCHIVO
git commit --no-edit
```

**Para que no pase:** repartan el trabajo por archivos, hagan `git pull` antes de empezar y `git push` apenas terminen.

### 11. Se abrió una pantalla rara con `Merge branch 'main'`

**Lo que ven.** Después de un `git pull`, la terminal se llena con un texto que empieza con `Merge branch 'main' of ...`, muchas líneas con `~` a la izquierda, y no responde como siempre.

**Qué pasó.** Git abrió un editor de texto (casi siempre `vim`) para que escriban el mensaje del commit que junta las dos historias. El mensaje que trae está bien.

**Qué hacer.** Opriman `Esc`, escriban `:wq` y opriman Enter. Las letras aparecen abajo a la izquierda. Si abajo dice `^X Exit`, el editor es otro (`nano`): opriman Ctrl+X.

**Para que no pase:** usen siempre `git pull --no-edit`.

### 12. `fatal: refusing to merge unrelated histories`

**Lo que ven**
```
fatal: refusing to merge unrelated histories
```

**Qué pasó.** El repositorio del equipo no salió de un *fork* del repositorio del curso. Alguien creó un repositorio vacío en GitHub y copió archivos adentro, así que las dos historias no tienen nada en común.

**Qué hacer.** No lo fuercen. Llamen al profesor. La solución limpia es hacer el *fork* como dice la Guía 0 y pasar la carpeta `equipo/` al repositorio nuevo, como en [el rescate](#el-rescate-cuando-nada-funciona).

### 13. `There is no tracking information for the current branch.`

**Lo que ven**
```
There is no tracking information for the current branch.
Please specify which branch you want to merge with.
See git-pull(1) for details.

    git pull <remote> <branch>
```

**Qué pasó.** Están en una rama que crearon en su computador y que GitHub no conoce todavía. `git status` dice el nombre de la rama en la primera línea.

**Qué hacer.** Si querían estar en `main`, vuelvan con `git switch main`. Si la rama es a propósito, súbanla una vez con `-u` y desde ahí `pull` y `push` funcionan solos:

```bash
git push -u origin NOMBRE_DE_LA_RAMA
```

---

## Al guardar (`git add`, `git commit`)

### 14. `nothing to commit, working tree clean`

**Lo que ven**
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

**Qué pasó.** No hay nada nuevo que guardar. O ya lo guardaron, o cambiaron archivos en otra carpeta (otra copia del repositorio, otro computador), o olvidaron guardar el archivo en el editor.

**Qué hacer.** Revisen con `pwd` que están en la carpeta que creen. Revisen que el editor no tenga el archivo sin guardar (un punto o un asterisco junto al nombre). Si todo eso está bien, no hay nada que hacer: ya está guardado.

### 15. `warning: ... LF will be replaced by CRLF`

**Lo que ven**
```
warning: in the working copy of 'equipo/correr.py', LF will be replaced by CRLF the next time Git touches it
```

**Qué pasó.** Windows y Mac terminan las líneas de los archivos de texto con caracteres distintos, y git avisa que los va a convertir.

**Qué hacer.** Nada. Es un aviso, no un error. El `add` se hizo.

### 16. `warning: adding embedded git repository`

**Lo que ven**
```
warning: adding embedded git repository: equipo/copia
hint: You've added another git repository inside your current repository.
...
hint: 	git rm --cached equipo/copia
```

**Qué pasó.** Clonaron un repositorio dentro de otro. Pasa, por ejemplo, cuando hacen `git clone` estando ya dentro de la carpeta del proyecto. GitHub va a mostrar esa carpeta vacía.

**Qué hacer.** Sáquenla del commit con la línea que el mismo mensaje sugiere, y después muevan esa carpeta fuera del repositorio:

```bash
git rm --cached equipo/copia
```

Para clonar, salgan primero con `cd ..` hasta una carpeta que no sea un repositorio (`git status` debe responder `fatal: not a git repository`).

### 17. `fatal: Unable to create '.../.git/index.lock': File exists.`

**Lo que ven**
```
fatal: Unable to create '/ruta/a/su/repositorio/.git/index.lock': File exists.

Another git process seems to be running in this repository, e.g.
an editor opened by 'git commit'. Please make sure all processes
are terminated then try again. If it still fails, a git process
may have crashed in this repository earlier:
remove the file manually to continue.
```

**Qué pasó.** Otro programa está usando git en esa carpeta (VS Code, GitHub Desktop, otra terminal), o un git anterior se cerró a la fuerza y dejó un candado.

**Qué hacer.** Cierren los otros programas y repitan. Si sigue, borren el candado. En Mac:

```bash
rm .git/index.lock
```

En Windows (PowerShell):

```powershell
Remove-Item .git\index.lock
```

---

## Al subir (`git push`)

### 18. `Your branch is ahead of 'origin/main'`

**Lo que ven** (en `git status`)
```
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)
```

**Qué pasó.** Hicieron commit pero no `push`. El trabajo está guardado en su computador y no en GitHub, así que no cuenta para la entrega.

**Qué hacer.** `git push`.

### 19. `! [rejected] main -> main (fetch first)`

**Lo que ven**
```
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/USUARIO/proyecto_final_introcc_MUNDO.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
```

**Qué pasó.** Un compañero subió algo después de su último `pull`. GitHub no deja subir encima sin que ustedes tengan primero lo de él.

**Qué hacer.** Traer y volver a subir:

```bash
git pull --no-edit
git push
```

Si el `pull` responde con la entrada 8 o la 10, resuélvanla primero. **Nunca** usen `git push --force`: borra en GitHub el trabajo de su compañero.

### 20. `fatal: Authentication failed`

**Lo que ven**
```
fatal: Authentication failed for 'https://github.com/USUARIO/proyecto_final_introcc_MUNDO.git/'
```
A veces antes aparece una línea `remote:` que dice que la contraseña ya no se acepta.

**Qué pasó.** GitHub no recibe la contraseña de la cuenta en la terminal. Pide un *token*, que es una clave larga creada para ese computador.

**Qué hacer.** En GitHub: **Settings**, **Developer settings**, **Personal access tokens**, **Tokens (classic)**, **Generate new token (classic)**. Marquen la casilla **repo**, generen el token y cópienlo (GitHub lo muestra una sola vez). Repitan el `git push`. Cuando pida `Username`, escriban su usuario; cuando pida `Password`, peguen el token. Al pegar no se ve nada en pantalla; es normal.

En Windows con Git for Windows suele abrirse una ventana del navegador para iniciar sesión, y no hace falta token.

### 21. `The requested URL returned error: 403`

**Lo que ven**
```
remote: Permission to USUARIO/proyecto_final_introcc_MUNDO.git denied to OTRO_USUARIO.
fatal: unable to access 'https://github.com/USUARIO/proyecto_final_introcc_MUNDO.git/': The requested URL returned error: 403
```

**Qué pasó.** Su usuario no es colaborador del repositorio del equipo, o la invitación no se aceptó. También pasa si están intentando subir al repositorio del curso (`cmorregof/...`): ahí nadie del curso tiene permiso.

**Qué hacer.** Revisen con `git remote -v` que `origin` es el repositorio del equipo. Si lo es, quien hizo el fork los invita en **Settings**, **Collaborators**, y ustedes aceptan el correo de GitHub. Si `origin` es el del curso, corríjanlo:

```bash
git remote set-url origin https://github.com/USUARIO/proyecto_final_introcc_MUNDO.git
```

### 22. `error: src refspec main does not match any`

**Lo que ven**
```
error: src refspec main does not match any
error: failed to push some refs to '...'
```

**Qué pasó.** Están intentando subir una rama `main` que no existe en su computador. Pasa en un repositorio sin ningún commit, o cuando la rama se llama de otra forma (por ejemplo `master`).

**Qué hacer.** Miren el nombre de su rama en la primera línea de `git status`. Si es su repositorio del proyecto y dice otra cosa, llamen al profesor: el *fork* del curso siempre trae `main` con commits.

---

## Para deshacer cosas

### 23. Cambié un archivo y quiero dejarlo como estaba

**Lo que ven** (en `git status --short`)
```
 M README.md
```

**Qué hacer.** Esto lo devuelve a como estaba en el último commit. **Borra lo que cambiaron en ese archivo**; no hay forma de recuperarlo después.

```bash
git restore README.md
```

Es lo que hay que hacer con cualquier archivo fuera de `equipo/` que aparezca modificado.

### 24. Borré un archivo sin querer

**Lo que ven**
```
 D equipo/g3_MUNDO.py
```

**Qué hacer.** Si el archivo estaba en algún commit, git lo tiene guardado:

```bash
git restore equipo/g3_MUNDO.py
```

Si nunca se le hizo commit, git no lo conoce y no puede devolverlo. Por eso conviene hacer commit seguido.

### 25. Agregué con `git add` algo que no debía

**Lo que ven**
```
A  equipo/basura.tmp
```

**Qué hacer.** Sacarlo de lo que se va a guardar, sin borrar el archivo:

```bash
git restore --staged equipo/basura.tmp
```

Si ya hicieron commit pero no `push`, vean la entrada siguiente.

### 26. Hice un commit equivocado y todavía no lo subí

**Qué hacer.** Esto deshace el último commit y deja sus cambios intactos, listos para corregir y volver a guardar:

```bash
git reset --soft HEAD~1
git status
```

Úsenlo **solo si no han hecho `push`**. Para saberlo: si `git status` dice `ahead of 'origin/main'`, no lo han subido.

### 27. Hice un commit equivocado y ya lo subí

**Qué hacer.** No se borra la historia: se agrega un commit nuevo que deshace el anterior.

```bash
git revert --no-edit HEAD
git push
```

Lo que ven:
```
[main 08f7975] Revert "commit que se subio mal"
```

Así nadie del equipo pierde nada, y el historial muestra lo que pasó.

---

## Otros

### 28. `You are in 'detached HEAD' state.`

**Lo que ven**
```
You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.
```

**Qué pasó.** Se pararon en un commit viejo para mirarlo, por ejemplo con `git checkout` y un código de commit. Lo que guarden ahí no queda en ninguna rama.

**Qué hacer.** Volver a la rama principal:

```bash
git switch main
```

### 29. La pantalla se queda quieta con `:` o `(END)` abajo

**Qué pasó.** Git mostró una salida larga (de `git log` o `git diff`) en un paginador, que espera teclas para avanzar.

**Qué hacer.** Opriman `q`. Para que no pase, pongan `--no-pager` justo después de `git`: `git --no-pager log --oneline -10`.

### 30. En Windows, el archivo se llama `EQUIPO.md.txt`

**Qué pasó.** Windows esconde las extensiones. Crearon `EQUIPO.md` con el Bloc de notas, que le agregó `.txt` sin mostrarlo.

**Qué hacer.** Cámbienle el nombre con git, para que git sepa que es el mismo archivo:

```bash
git mv equipo/EQUIPO.md.txt equipo/EQUIPO.md
git commit -m "Nombre correcto de EQUIPO.md"
git push
```

Para verlas siempre: en el Explorador de archivos, menú **Ver**, casilla **Extensiones de nombre de archivo**.

### 31. Trabajamos con ramas y pull requests

Se puede, y es una buena práctica. Tres cuidados:

- Lo que cuenta para cada entrega es lo que está en `main` del repositorio del equipo a la hora del corte. Hagan el *merge* del pull request antes.
- Las actualizaciones del curso se traen estando en `main`: `git switch main` y luego `git pull --no-edit curso main`.
- Antes de crear una rama nueva, traigan lo último de `main`, para no partir de una versión vieja.

---

## El rescate: cuando nada funciona

Si el repositorio de su computador quedó en un estado que nadie entiende, no borren nada todavía. Lo más seguro es clonar una copia nueva al lado y pasarle su trabajo.

1. Salgan de la carpeta y clonen al lado con otro nombre:

   ```bash
   cd ..
   git clone https://github.com/USUARIO/proyecto_final_introcc_MUNDO.git rescate_MUNDO
   cd rescate_MUNDO
   git remote add curso https://github.com/cmorregof/proyecto_final_introcc.git
   git config pull.rebase false
   ```

2. Copien su carpeta `equipo/` vieja encima de la nueva. En Mac:

   ```bash
   cp -R ../proyecto_final_introcc_MUNDO/equipo/ equipo/
   ```

   En Windows (PowerShell):

   ```powershell
   Copy-Item -Recurse -Force ..\proyecto_final_introcc_MUNDO\equipo\* equipo\
   ```

3. Miren qué cambió respecto a GitHub y suban solo si tiene sentido:

   ```bash
   git status
   git add equipo
   git commit -m "Rescate: trabajo de equipo/ desde la copia vieja"
   git push
   ```

4. Cuando confirmen en GitHub que todo está, borren la carpeta vieja y renombren la nueva si quieren.

El trabajo que no tuvo commit solo existe en la carpeta vieja. Por eso el paso 2 copia desde ahí y no al revés.

---

## Lo que nunca se hace

- **`git push --force`.** Borra en GitHub lo que subieron otros.
- **Borrar la carpeta `.git`.** Es la historia completa del repositorio. Sin ella, la carpeta deja de ser un repositorio.
- **Modificar archivos fuera de `equipo/`.** Chocan con el siguiente `git pull` del curso. Si creen que hay un error en un mundo o en el motor, avísenle al profesor.
- **Clonar dentro de otro repositorio.** Ver la entrada 16.
- **Subir claves o tokens.** El repositorio es público.
