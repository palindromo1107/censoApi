CREATE TABLE IF NOT EXISTS tb_instituicao_encino (
    id INTEGER PRIMARY KEY,
    co_entidade INTEGER NOT NULL,
    no_entidade TEXT NOT NULL,
    no_uf TEXT NOT NULL,
    sg_uf TEXT NOT NULL,
    co_uf INTEGER NOT NULL,
    no_municipio INTEGER NOT NULL,
    co_municipio INTEGER NOT NULL,
    nu_ano_censo INTEGER NOT NULL,
    qt_mat_bas INTEGER NOT NULL,
    qt_mat_inf INTEGER NOT NULL,
    qt_mat_fund INTEGER NOT NULL,
    qt_mat_med INTEGER NOT NULL,
    qt_mat_prof INTEGER NOT NULL,
    qt_mat_eja INTEGER NOT NULL,
    qt_mat_esp INTEGER NOT NULL,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted TIMESTAMP DEFAULT NULL
);

CREATE TABLE IF NOT EXISTS tb_instituicao_curso (
    id INTEGER PRIMARY KEY,
    id_instituicao INTEGER NOT NULL,
    co_curso INTEGER NOT NULL,
    no_curso VARCHAR(255) NOT NULL,
    nu_ano_censo INTEGER NOT NULL,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_curso_instituicao
        FOREIGN KEY (id_instituicao)
        REFERENCES tb_instituicao_encino (id)
        ON UPDATE CASCADE
        ON DELETE CASCADE,

    CONSTRAINT uq_instituicao_curso_ano
        UNIQUE (id_instituicao, co_curso, nu_ano_censo)
);

CREATE INDEX IF NOT EXISTS idx_instituicao_curso_instituicao
    ON tb_instituicao_curso (id_instituicao);
