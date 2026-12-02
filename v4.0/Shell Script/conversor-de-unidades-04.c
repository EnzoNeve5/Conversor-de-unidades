#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main(void) {
    const char *script_path = "./conversor-de-unidades-04.sh";

    if (access(script_path, F_OK) != 0) {
        fprintf(stderr, "Erro: '%s' não encontrado no diretório atual: %s\n",
                script_path, strerror(errno));
        return EXIT_FAILURE;
    }

    if (access(script_path, X_OK) != 0) {
        fprintf(stderr, "Erro: '%s' não tem permissão de execução (%s). Rode: chmod +x %s\n",
                script_path, strerror(errno), script_path);
        return EXIT_FAILURE;
    }

    char *const args[] = {
        "/bin/bash",
        "./conversor-de-unidades-04.sh",
        NULL
    };

    execv("/bin/bash", args);

    /* Só chega aqui se execv falhar */
    perror("Falha ao executar /bin/bash");
    return EXIT_FAILURE;
}