package com.adso.pom.tests;

import com.adso.pom.pages.LoginPage;
import com.adso.pom.pages.OrdenPedidoPage;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;

import java.io.File;

import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * TEST CLASS: OrdenPedidoTest (GAES 5 - SaborExpress_ADSO)
 * Responsabilidad: Orquestar el flujo E2E (Inicio de Sesión + Creación de
 * OrdenPedido)
 * mediante el patrón Page Object Model (POM) y ejecutar aserciones JUnit 5 en
 * modo Headless.
 */
public class OrdenPedidoTest {

    private WebDriver driver;
    private LoginPage loginPage;
    private OrdenPedidoPage ordenPedidoPage;
    private String baseUrl;

    @BeforeEach
    public void setUp() {
        baseUrl = System.getenv().getOrDefault("APP_BASE_URL", "http://127.0.0.1:8000");

        ChromeOptions options = new ChromeOptions();

        // Si se ejecuta dentro del contenedor Linux (Jenkins/Docker), usa Chromium del
        // sistema
        File chromiumLinux = new File("/usr/bin/chromium");
        if (chromiumLinux.exists()) {
            options.setBinary("/usr/bin/chromium");
            System.setProperty("webdriver.chrome.driver", "/usr/bin/chromedriver");
        }

        // Banderas obligatorias para ejecución desatendida (Headless) en servidores CI
        options.addArguments("--headless=new");
        options.addArguments("--no-sandbox");
        options.addArguments("--disable-dev-shm-usage");
        options.addArguments("--window-size=1920,1080");
        options.addArguments("--remote-allow-origins=*");

        driver = new ChromeDriver(options);
        loginPage = new LoginPage(driver);
        ordenPedidoPage = new OrdenPedidoPage(driver);
    }

    @Test
    @DisplayName("CP01 - Inicio de Sesión y Creación Exitosa de OrdenPedido en SaborExpress_ADSO")
    public void testCreacionOrdenPedidoExitosa() {
        System.out.println("Ejecutando CP01 con Patrón POM en modo Headless sobre SaborExpress_ADSO...");

        // 1. Iniciar sesión en el panel administrativo de SaborExpress_ADSO
        driver.get(baseUrl + "/admin/login/");
        loginPage.iniciarSesion("admin_ci", "SaborCI2026*");

        // 2. Abrir el formulario real de creación de OrdenPedido y diligenciar los
        // datos
        driver.get(baseUrl + "/admin/pedidos/ordenpedido/add/");
        ordenPedidoPage.diligenciarOrden(
                "ORD-CI-001",
                "4",
                "Diego Alejandro",
                "Bandeja paisa",
                "Limonada de coco",
                "Sin chicharrón - Prueba automatizada CI",
                "38000.00",
                "En Preparación");

        // 3. Guardar la orden de pedido
        ordenPedidoPage.guardarOrden();

        // 4. Obtener mensaje real de confirmación de Django Admin
        String mensajeObtenido = ordenPedidoPage.obtenerMensajeConfirmacion();
        System.out.println("Mensaje devuelto por SaborExpress_ADSO: \"" + mensajeObtenido + "\"");

        // 5. ASERCIÓN JUNIT 5 (Quality Gate): validar que la orden fue creada
        // correctamente
        assertTrue(
                mensajeObtenido.contains("ORD-INEXISTENTE-999"),
                "LA PRUEBA FALLÓ: El mensaje de confirmación de SaborExpress_ADSO no fue el esperado.");

        System.out.println("PRUEBA PASÓ: OrdenPedido creada y verificada correctamente.");
    }

    @AfterEach
    public void tearDown() {
        if (driver != null) {
            System.out.println("Cerrando sesión de Chrome Headless...");
            driver.quit();
        }
    }
}