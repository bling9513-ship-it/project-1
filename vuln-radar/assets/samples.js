/* '3초 체험' 샘플 — 실제 입력 파일과 같은 형식의 예시 내용 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.VR_SAMPLES = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  var npm = {
    key: "npm",
    label: "Node.js 웹서비스",
    hint: "package.json · 스타터 CMS API",
    file: "package.json",
    text: JSON.stringify(
      {
        name: "content-api",
        version: "2.4.0",
        private: true,
        packageManager: "pnpm@12.4.0",
        engines: { node: ">=20" },
        dependencies: {
          "@strapi/plugin-users-permissions": "4.25.1",
          "@strapi/strapi": "4.25.1",
          "@tensei/auth": "0.19.0",
          express: "4.19.2",
          knex: "3.1.0"
        },
        devDependencies: {
          typescript: "5.4.5",
          vitest: "1.6.0"
        }
      },
      null,
      2
    )
  };

  var pip = {
    key: "pip",
    label: "Python FastAPI",
    hint: "requirements.txt · AI 기능 포함 API",
    file: "requirements.txt",
    text: [
      "fastapi==0.115.0",
      "uvicorn[standard]==0.32.0",
      "sqlalchemy==2.0.36",
      "pydantic==2.9.2",
      "litellm==1.95.0",
      "nbconvert==7.17.1",
      "django-tenants==3.8.0",
      "arize-phoenix==14.2.0",
      "gpustack==2.1.0",
      "httpx>=0.27"
    ].join("\n")
  };

  var maven = {
    key: "maven",
    label: "Java Spring",
    hint: "pom.xml · Spring Boot + 레거시 SOAP 연동",
    file: "pom.xml",
    text: [
      '<?xml version="1.0" encoding="UTF-8"?>',
      '<project xmlns="http://maven.apache.org/POM/4.0.0">',
      "  <modelVersion>4.0.0</modelVersion>",
      "  <groupId>kr.example</groupId>",
      "  <artifactId>catalog-api</artifactId>",
      "  <version>1.0.0</version>",
      "  <parent>",
      "    <groupId>org.springframework.boot</groupId>",
      "    <artifactId>spring-boot-starter-parent</artifactId>",
      "    <version>3.3.4</version>",
      "  </parent>",
      "  <properties>",
      "    <java.version>21</java.version>",
      "    <spring-ai.version>1.0.0</spring-ai.version>",
      "  </properties>",
      "  <dependencies>",
      "    <dependency>",
      "      <groupId>org.springframework.boot</groupId>",
      "      <artifactId>spring-boot-starter-web</artifactId>",
      "    </dependency>",
      "    <dependency>",
      "      <groupId>org.springframework.ai</groupId>",
      "      <artifactId>spring-ai-openai-spring-boot-starter</artifactId>",
      "      <version>${spring-ai.version}</version>",
      "    </dependency>",
      "    <dependency>",
      "      <groupId>org.apache.axis</groupId>",
      "      <artifactId>axis</artifactId>",
      "      <version>1.4</version>",
      "    </dependency>",
      "    <dependency>",
      "      <groupId>io.micrometer</groupId>",
      "      <artifactId>micrometer-tracing-bridge-brave</artifactId>",
      "    </dependency>",
      "  </dependencies>",
      "</project>"
    ].join("\n")
  };

  return { npm: npm, pip: pip, maven: maven, list: [npm, pip, maven] };
});
