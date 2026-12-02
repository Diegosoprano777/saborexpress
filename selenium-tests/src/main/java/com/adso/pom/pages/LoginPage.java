package com.adso.pom.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.time.Duration;

/**
 * PAGE OBJECT: LoginPage
 * Encapsula los localizadores y acciones del módulo de Inicio de Sesión
 * del panel administrativo de SaborExpress_ADSO (/admin/login/).
 */
public class LoginPage {

    private final WebDriver driver;
    private final WebDriverWait wait;

    private final By campoUsuario = By.id("id_username");
    private final By campoContrasena = By.id("id_password");
    private final By botonIngresar = By.cssSelector("input[type='submit']");

    public LoginPage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(10));
    }

    public void iniciarSesion(String usuario, String contrasena) {
        wait.until(ExpectedConditions.visibilityOfElementLocated(campoUsuario)).sendKeys(usuario);
        driver.findElement(campoContrasena).sendKeys(contrasena);
        driver.findElement(botonIngresar).click();
    }
}