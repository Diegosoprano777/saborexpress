package com.adso.pom.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.Select;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.time.Duration;

/**
 * PAGE OBJECT: OrdenPedidoPage
 * Encapsula los localizadores y acciones del formulario de creación de
 * órdenes de pedido de SaborExpress_ADSO (/admin/pedidos/ordenpedido/add/).
 */
public class OrdenPedidoPage {

    private final WebDriver driver;
    private final WebDriverWait wait;

    private final By campoCodigoOrden = By.id("id_codigo_orden");
    private final By campoNumeroMesa = By.id("id_numero_mesa");
    private final By campoMesero = By.id("id_mesero_responsable");
    private final By campoPlato = By.id("id_plato_principal");
    private final By campoBebida = By.id("id_bebida");
    private final By campoObservaciones = By.id("id_observaciones_cocina");
    private final By campoSubtotal = By.id("id_subtotal");
    private final By selectEstado = By.id("id_estado_orden");
    private final By botonGuardar = By.name("_save");
    private final By mensajeExito = By.cssSelector("ul.messagelist li.success");

    public OrdenPedidoPage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(10));
    }

    public void diligenciarOrden(
            String codigo,
            String mesa,
            String mesero,
            String plato,
            String bebida,
            String observaciones,
            String subtotal,
            String estado) {
        wait.until(ExpectedConditions.visibilityOfElementLocated(campoCodigoOrden)).sendKeys(codigo);
        driver.findElement(campoNumeroMesa).sendKeys(mesa);
        driver.findElement(campoMesero).sendKeys(mesero);
        driver.findElement(campoPlato).sendKeys(plato);
        driver.findElement(campoBebida).sendKeys(bebida);
        driver.findElement(campoObservaciones).sendKeys(observaciones);
        driver.findElement(campoSubtotal).sendKeys(subtotal);
        new Select(driver.findElement(selectEstado)).selectByVisibleText(estado);
    }

    public void guardarOrden() {
        driver.findElement(botonGuardar).click();
    }

    public String obtenerMensajeConfirmacion() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(mensajeExito)).getText();
    }
}