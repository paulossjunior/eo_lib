# Feature Specification: Modelo Conceitual de Times

**Feature Branch**: `001-team-social-model`  
**Created**: 2025-12-28  
**Status**: Draft  
**Input**: User description (source): modelar times como agentes sociais intencionais, com participação explícita (Team Membership), papéis, propósitos, projetos e organizações.

## User Scenarios & Testing *(mandatory)*

<!--
  IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance.
  Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them,
  you should still have a viable MVP (Minimum Viable Product) that delivers value.
  
  Assign priorities (P1, P2, P3, etc.) to each story, where P1 is the most critical.
  Think of each story as a standalone slice of functionality that can be:
  - Developed independently
  - Tested independently
  - Deployed independently
  - Demonstrated to users independently
-->

### User Story 1 - Representar pertencimento e papéis (Priority: P1)

Como pessoa desenvolvedora de uma aplicação consumidora, eu quero representar pessoas, times e suas participações (Team Membership) com papéis explícitos, para que o time possa ser tratado como um agente social coletivo consistente (não apenas uma lista de pessoas).

**Why this priority**: Esta é a base do domínio: a relação pessoa–papel–time não é implícita e precisa existir para qualquer modelagem útil.

**Independent Test**: É possível testar criando uma organização, uma pessoa, um time e uma membership com papéis, validando invariantes e consultando memberships por time e por pessoa.

**Acceptance Scenarios**:

1. **Given** uma organização, uma pessoa, um time e um papel reconhecido pela organização, **When** eu crio uma Team Membership ligando pessoa+time+papel, **Then** a membership existe e pode ser recuperada por pessoa e por time.
2. **Given** uma Team Membership sem papéis associados, **When** eu valido o modelo, **Then** a validação falha com erro explícito e legível.
3. **Given** uma pessoa participa de múltiplos times, **When** eu consulto as memberships da pessoa, **Then** todas as memberships são retornadas sem ambiguidade.

---

### User Story 2 - Modelar propósitos/intencionalidade do time (Priority: P2)

Como pessoa desenvolvedora de uma aplicação consumidora, eu quero registrar um ou mais propósitos (Team Purpose) de um time, para que a existência do time seja justificável e suas intenções sejam rastreáveis.

**Why this priority**: Propósito diferencia um “grupo” de um agente social intencional; também orienta validações e uso em projetos/organizações.

**Independent Test**: É possível testar criando um time, atribuindo propósitos, validando o mínimo de 1 propósito, e recuperando propósitos por time.

**Acceptance Scenarios**:

1. **Given** um time sem propósitos, **When** eu tento finalizar/validar o time, **Then** a validação falha indicando ausência de propósito.
2. **Given** um time com dois propósitos, **When** eu recupero os propósitos do time, **Then** ambos são retornados e identificáveis.

---

### User Story 3 - Contextualizar times em projetos e organizações (Priority: P3)

Como pessoa desenvolvedora de uma aplicação consumidora, eu quero distinguir times de projeto e times organizacionais, para representar corretamente o contexto de atuação do time e sua relação com projetos e organizações.

**Why this priority**: Diferenciação de contexto evita ambiguidade: projetos são realizados por times; organizações dão significado institucional a times, projetos e papéis.

**Independent Test**: É possível testar criando um projeto, criando um time de projeto associado ao projeto, criando um time organizacional, e validando consultas e regras de consistência.

**Acceptance Scenarios**:

1. **Given** um projeto e um time de projeto associado, **When** eu consulto os times do projeto, **Then** o time de projeto é retornado.
2. **Given** um time marcado como time de projeto sem projeto associado, **When** eu valido o modelo, **Then** a validação falha com erro explícito.

---

[Add more user stories as needed, each with an assigned priority]

### Edge Cases

- Pessoa com múltiplos papéis no mesmo time (um ou mais papéis na mesma membership).
- Tentativa de criar membership duplicada (mesma pessoa e mesmo time) deve ter comportamento determinístico.
- Papel inexistente ou fora do contexto da organização do time.
- Time sem propósito (proibido) vs. time “em formação” (permitido apenas antes de validação/finalização).
- Projeto sem time associado: permitido como “planejado”, mas não como “realizado”.
- Pessoa participando de times em organizações diferentes.

## Requirements *(mandatory)*

<!--
  ACTION REQUIRED: The content in this section represents placeholders.
  Fill them out with the right functional requirements.
-->

### Functional Requirements

- **FR-001**: O sistema MUST representar **Pessoa** como agente físico com identidade estável e atributos mínimos (ex.: identificador e nome).
- **FR-002**: O sistema MUST representar **Organização** como contexto institucional no qual times, papéis e projetos são reconhecidos.
- **FR-003**: O sistema MUST representar **Time** como agente social coletivo com identidade própria e com **um ou mais propósitos**.
- **FR-004**: O sistema MUST representar explicitamente **Team Membership** ligando Pessoa ↔ Time ↔ Papel(is), sem inferência implícita.
- **FR-005**: O sistema MUST permitir que uma Team Membership contenha **um ou mais papéis**.
- **FR-006**: O sistema MUST suportar especialização de time por contexto: **Time de Projeto** e **Time Organizacional**.
- **FR-007**: O sistema MUST representar **Projeto** como objeto social realizado por um ou mais times de projeto.
- **FR-008**: O sistema MUST fornecer **validação** de consistência conceitual e MUST retornar erros com mensagens claras (sem depender de UI).
- **FR-009**: O sistema MUST permitir consultas de leitura:
  - listar memberships por time
  - listar memberships por pessoa
  - listar times por organização
  - listar times de projeto por projeto
- **FR-010**: O sistema MUST expor abstrações (repositórios) para que aplicações consumidoras possam persistir/carregar o modelo sem acoplamento a um mecanismo específico.

### Key Entities *(include if feature involves data)*

- **Person**: agente físico; atributos mínimos: `id`, `name`.
- **Organization**: contexto institucional; atributos mínimos: `id`, `name`.
- **Role**: papel reconhecido no contexto de uma organização (ex.: desenvolvedor, líder técnico, gestor).
- **Team**: agente social coletivo; atributos mínimos: `id`, `name`; possui propósitos e memberships.
- **TeamPurpose**: intenção/propósito do time; atributos mínimos: `id`, `statement`.
- **TeamMembership**: pertencimento explícito; liga `person` + `team` + `roles` (um ou mais).
- **Project**: objeto social realizado por times; atributos mínimos: `id`, `name`.
- **ProjectTeam**: especialização de Team associada a um Project.
- **OrganizationalTeam**: especialização de Team vinculada a uma Organization.

## Design (IEEE SDD-style) *(mandatory)*

<!--
  ACTION REQUIRED: This section must be written in an IEEE SDD-inspired structure.
  Keep it concise but complete enough that another engineer can implement from it.
  Ensure traceability from FR-### to design and tests.
-->

### Purpose & Scope

Definir um modelo conceitual consistente para representar times como agentes sociais intencionais, explicitando pertencimento (membership), papéis, propósitos e o contexto institucional (organização) e de execução (projeto).

Fora de escopo:
- organogramas detalhados, níveis hierárquicos e políticas de autorização
- UI, controllers de framework, endpoints HTTP
- dados sensíveis pessoais além do mínimo necessário para identidade

### Context & Assumptions

- Assumptions:
  - Identificadores (`id`) são fornecidos pela aplicação consumidora e são estáveis.
  - Uma Team Membership é única por (person, team) e contém um conjunto de papéis.
  - Papéis (Role) são reconhecidos no contexto de uma Organization.
  - Um time é “válido/finalizado” apenas quando tem ao menos 1 propósito.
  - Um Project pode existir sem time associado (estado “planejado”); “realizado” quando associado a pelo menos 1 ProjectTeam.
- Dependencies:
  - Nenhuma dependência externa é necessária para o modelo conceitual.

### Decomposition (MVC for library: Models/Services/Repositories/Adapters)

- Models:
  - Person, Organization, Role, Team, TeamPurpose, TeamMembership, Project (+ especializações de Team)
- Services (use-cases):
  - cadastro/atualização de times, propósitos e memberships
  - validação de invariantes do domínio
  - consultas de leitura (listagens por pessoa/time/organização/projeto)
- Repositories:
  - abstrações para salvar/carregar entidades e agregados (sem impor tecnologia)
- Adapters:
  - fora do escopo do MVP; se existirem, devem ser finos e sem lógica de negócio

### Architecture Decisions (Pydantic v2 + SQLAlchemy 2.x)

Esta seção documenta decisões e padrões recomendados para construir uma *biblioteca de domínio* Python com validação (Pydantic v2) e mapeamento ORM (SQLAlchemy 2.x), mantendo separação limpa entre:

- **Domain Models**: regras/invariantes e comportamento; sem dependência de Pydantic/SQLAlchemy.
- **DTOs/Schemas**: validação e (de)serialização na borda (entradas/saídas de casos de uso).
- **Persistence Models**: mapeamento relacional e detalhes de storage.

#### Decision 1: Domain puro (sem ORM/validator)

- **Decision**: Entidades e Value Objects do domínio serão classes Python “puras” (ex.: `dataclasses`), e invariantes serão aplicadas via construtores/factories/métodos de domínio + serviços.
- **Rationale**:
  - evita acoplamento a frameworks e mantém o domínio portável (FR-010)
  - facilita testes rápidos e determinísticos (sem sessão/DB)
  - impede “leak” de detalhes de persistência (lazy-loading, sessão) para regras de negócio
- **Pros**: alta clareza de responsabilidades; baixo acoplamento; refactors mais seguros.
- **Cons**: exige mapeamento explícito (domain ↔ DTO ↔ ORM) e disciplina de camadas.

#### Decision 2: Pydantic v2 apenas nas bordas (DTOs)

- **Decision**: Pydantic v2 será usado para:
  - DTOs de entrada/saída dos serviços (commands/queries/results)
  - validação de payloads externos e serialização
  - normalização de tipos (ex.: `UUID`, datas, listas, strings não vazias)
  - *não* será usado como a representação interna “oficial” do domínio.
- **Rationale**:
  - reduz dependência transitiva no núcleo do domínio
  - Pydantic é excelente em validação/IO; domínio é excelente em invariantes e comportamento
  - evita modelagem “anêmica” guiada por schema
- **Pros**: DTOs consistentes e bem tipados; integração fácil com consumidores.
- **Cons**: validações podem ficar duplicadas se invariantes do domínio não forem bem definidas.

Regras práticas com Pydantic v2:
- Use `BaseModel` para DTOs, `ConfigDict(frozen=True)` para objetos imutáveis de saída.
- Prefira `TypeAdapter`/`model_validate` na borda e construtores/factories do domínio no núcleo.
- Não faça DTO “vazar” para dentro do domínio (serviço converte DTO → domain).

#### Decision 3: SQLAlchemy 2.x isolado no adaptador de persistência

- **Decision**: O mapeamento ORM ficará em um pacote de infraestrutura (adapter). Repositórios terão interfaces no domínio e implementações concretas em infraestrutura.
- **Rationale**:
  - mantém o domínio independente e permite trocar mecanismo de persistência
  - facilita ter implementações alternativas (in-memory para testes; SQLAlchemy para produção)
  - impede que `Session`/transações contaminem casos de uso
- **Pros**: substituível, testável, alinhado ao FR-010.
- **Cons**: mais código de “cola” (mappers, conversores, unit-of-work).

#### Recommended Package Structure

Estrutura recomendada para uma biblioteca (sem controllers/endpoints):

```
src/eo_lib/
  domain/
    models/          # entidades + value objects
    services/        # casos de uso (aplicação)
    repositories/    # interfaces (ports)
    errors.py        # erros do domínio/aplicação
  schemas/
    inputs.py        # DTOs de comando (Pydantic)
    outputs.py       # DTOs de saída/consulta (Pydantic)
  persistence/
    sqlalchemy/
      models.py      # classes Declarative ORM
      mappers.py     # domain <-> orm (conversões)
      repositories.py# implementações de repos (adapters)
      uow.py         # Unit of Work (gerencia Session/commit/rollback)
```

Observações:
- `domain/` não importa nada de `schemas/` ou `persistence/`.
- `schemas/` pode importar tipos do domínio (ex.: tipos de ID), mas não deveria chamar DB.
- `persistence/` pode importar domínio para montar/retornar entidades.

#### Concrete Mapping Approach (recomendado)

**Approach A (recomendado): SQLAlchemy Declarative separado + mapeamento explícito**

- **Como**:
  - `domain.models.Team` é uma `@dataclass` (ou classe normal) com invariantes.
  - `persistence.sqlalchemy.models.TeamRow` é `DeclarativeBase` com `Mapped[...]`.
  - `persistence.sqlalchemy.mappers` converte `TeamRow` ↔ `Team` e lida com coleções (purposes, memberships).
- **Por que**: separação mais forte, clareza de fronteiras; domínio não conhece ORM.
- **Trade-offs**: mais “cerimônia” (mappers), mas reduz risco de acoplamento e efeitos colaterais.

Padrões recomendados para esse approach:
- Use **Repository + Unit of Work**: serviços recebem `uow` e repositórios; transação fica fora do domínio.
- Prefira **retornar agregados completos** quando necessário (ex.: Team com purposes/memberships) e deixe a estratégia de carregamento (eager/lazy) como detalhe do repositório.
- Centralize **conversões** em um lugar (evita lógica duplicada em cada repo).

#### Alternatives Considered (com prós/cons)

**Alternative B: Mapear o domínio diretamente com SQLAlchemy (imperative mapping ou Declarative no próprio domínio)**
- **Pros**: menos conversões; menos classes duplicadas.
- **Cons**: domínio passa a depender de SQLAlchemy; risco de vazamento de sessão/lazy-load; dificulta trocar persistência.
- **Quando usar**: sistemas pequenos, baixo risco de troca de tecnologia, time confortável com acoplamento.

**Alternative C: SQLAlchemy “mapped dataclasses”**
- **Pros**: classes mais leves; integração com `dataclasses`; reduz boilerplate em modelos ORM.
- **Cons**: ainda mistura persistência e modelo; pode confundir invariantes de domínio com constraints de DB; tooling/typing pode ficar mais sensível.
- **Quando usar**: se o objetivo é simplificar modelos *de persistência* (não os de domínio) mantendo ainda assim um `persistence/...` separado.

**Alternative D: Pydantic como modelo de domínio (Pydantic-first)**
- **Pros**: validação automática; serialização fácil.
- **Cons**: domínio acoplado a Pydantic; incentiva regras no schema em vez de comportamento; pode dificultar performance/semântica de invariantes complexas.
- **Quando usar**: bibliotecas focadas em schema/IO, com pouca lógica de domínio.

#### Summary of Decisions

- Domain puro e independente (sem SQLAlchemy/Pydantic).
- Pydantic v2 apenas para DTOs nas bordas dos serviços.
- SQLAlchemy isolado em infraestrutura com repos + UoW.
- Mapeamento explícito domain ↔ ORM (Approach A) como padrão.

### Diagrams (UML via Mermaid)

<!--
  ACTION REQUIRED: Include Mermaid diagrams as the source of truth.
  Do NOT embed screenshots as the primary representation.
-->

#### Architecture

```mermaid
flowchart LR
  subgraph Adapters
    App[Aplicação Consumidora]
  end

  subgraph Services
    TeamSvc[Serviços de Times (use-cases)]
    Validation[Validação de Consistência]
  end

  subgraph Repositories
    TeamRepo[(Team Repository)]
    OrgRepo[(Organization Repository)]
  end

  Storage[(Persistência / Sistema Externo)]

  App --> TeamSvc
  App --> Validation
  TeamSvc --> TeamRepo
  TeamSvc --> OrgRepo
  TeamRepo --> Storage
  OrgRepo --> Storage
```

#### Domain Model

```mermaid
classDiagram
  class Person {
    +id
    +name
  }
  class Organization {
    +id
    +name
  }
  class Role {
    +id
    +name
  }
  class Team {
    +id
    +name
  }
  class TeamPurpose {
    +id
    +statement
  }
  class TeamMembership {
    +id
  }
  class Project {
    +id
    +name
  }
  class ProjectTeam
  class OrganizationalTeam

  Organization "1" --> "0..*" Team : reconhece
  Organization "1" --> "0..*" Role : define
  Organization "1" --> "0..*" Project : contextualiza

  Team "1" --> "1..*" TeamPurpose : possui
  Team "1" --> "0..*" TeamMembership : inclui
  TeamMembership "1" --> "1" Person : pessoa
  TeamMembership "1" --> "1" Team : time
  TeamMembership "1" --> "1..*" Role : exerce

  Team <|-- ProjectTeam
  Team <|-- OrganizationalTeam
  ProjectTeam "1" --> "1" Project : realiza
  OrganizationalTeam "1" --> "1" Organization : pertence
```

### Interfaces & Error Model

- Public API surface (conceitual):
  - criação/atualização de entidades (Person/Organization/Role/Team/Project)
  - operações de time: adicionar propósito, adicionar membership, listar memberships
  - validação: validar time, validar organização (consistência de roles e vínculos)
- Inputs/outputs:
  - entidades identificáveis e agregados (time com propósitos e memberships)
  - resultados de consultas (coleções ordenáveis) e resultados de validação (sucesso/erros)
- Errors/exceptions:
  - erros de validação devem informar: regra violada, entidade(s) envolvidas e mensagem legível

### Data Design

- Entity invariants (mínimos):
  - Team MUST ter ao menos 1 TeamPurpose para ser considerado válido/finalizado.
  - TeamMembership MUST referenciar exatamente 1 Person e 1 Team.
  - TeamMembership MUST ter ao menos 1 Role.
  - Role MUST ser reconhecido no contexto da Organization do time.
  - ProjectTeam MUST possuir Project associado.
- Persistence/external access:
  - armazenamento e carregamento do modelo MUST ocorrer via repositórios (interfaces), para permitir integração por aplicações consumidoras.

### Behavior / Use-Cases

- UC1: Criar time e adicionar memberships
  - entrada: organização, time, pessoa, papéis
  - saída: team atualizado (membership criada) + confirmação de consulta por time/pessoa
- UC2: Definir propósitos do time
  - entrada: time + lista de propósitos
  - saída: team válido/finalizável
- UC3: Associar times a projetos e organizações
  - entrada: projeto + time de projeto
  - saída: consultas por projeto retornam times associados

### Quality Attributes

- Performance:
  - validação de um modelo com 10.000 memberships deve completar em tempo aceitável para uso em aplicações (meta: <= 2s em ambiente de CI padrão).
- Security:
  - o modelo deve evitar armazenar dados pessoais além do necessário para identidade (ex.: nome/id).
- Observability:
  - erros de validação devem ser estruturados o suficiente para diagnóstico (ex.: código/causa + mensagem humana).

### Traceability

- FR-001 → Person (Model) → testes unitários de criação/identidade
- FR-002 → Organization/Role (Models) → testes unitários de contexto institucional
- FR-003 → Team + TeamPurpose (Models) → testes de invariantes (mínimo 1 propósito)
- FR-004 → TeamMembership (Model) → testes de link explícito person↔team↔roles
- FR-005 → TeamMembership.roles (Model) → testes de múltiplos papéis
- FR-006 → ProjectTeam/OrganizationalTeam (Models) → testes de especialização/consistência
- FR-007 → Project + vínculo ProjectTeam→Project → testes de consulta por projeto
- FR-008 → Serviço de validação (Service) → testes de erros legíveis e determinísticos
- FR-009 → Serviços de consulta (Service) → testes de listagens por pessoa/time/org/projeto
- FR-010 → Repositórios (Repository interfaces) → testes de contrato (portas) e integração com implementação em memória

## Success Criteria *(mandatory)*

<!--
  ACTION REQUIRED: Define measurable success criteria.
  These must be technology-agnostic and measurable.
-->

### Measurable Outcomes

- **SC-001**: Todas as acceptance scenarios (US1–US3) são automatizáveis e passam.
- **SC-002**: O modelo suporta, sem degradação perceptível, a validação e consultas básicas para ao menos 10.000 memberships.
- **SC-003**: 100% dos requisitos FR-001..FR-010 possuem rastreabilidade explícita (design → testes).
- **SC-004**: Uma aplicação consumidora consegue integrar persistência trocando apenas a implementação de repositórios, sem alterar modelos/serviços.
