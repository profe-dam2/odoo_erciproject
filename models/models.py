# -*- coding: utf-8 -*-

from odoo import models, fields, api, exceptions
from datetime import date
from dateutil.relativedelta import *

def validar_dni(dni):

    dni = dni.upper().strip()

    if len(dni) != 9:
        return False

    LETRAS_DNI = 'TRWAGMYFPDXBNJZSQVHLCKE'

    cuerpo = dni[:-1]
    letra_introducida = dni[-1]

    if cuerpo[0] in 'XYZ':
        mapeo_nie = {'X': '0', 'Y': '1', 'Z': '2'}
        cuerpo = mapeo_nie[cuerpo[0]] + cuerpo[1:]

    if not cuerpo.isdigit() or len(cuerpo) != 8:
        return False

    numero = int(cuerpo)

    posicion_letra = numero % 23
    letra_calculada = LETRAS_DNI[posicion_letra]

    return letra_introducida == letra_calculada


class Departamento(models.Model):
    _name = 'erciprojects.departamento'
    _description = 'Define los atributos de un dpto'
    _rec_name = 'nombreDpto'
    

    # Atributos
    nombreDpto = fields.Char(string='Nombre departamento', required=True)

    # Relación entre tablas
    empleado_ids = fields.One2many('erciprojects.empleado', 'departamento_id', string = 'Empleados')

class Empleado(models.Model): 
    _name = 'erciprojects.empleado'
    _description = 'Define los atributos de un empleado'
    _rec_name = 'nombreEmpleado'
    
    
    # Atributos
    dniEmpleado = fields.Char(string='DNI', required=True)
    nombreEmpleado = fields.Char(string='Nombre', required=True)
    fechaNacimiento = fields.Date(string='Fecha de nacimiento', required=True, default=fields.Date.today)
    direccion = fields.Char(string = 'Dirección')
    
    # Relación entre tablas
    departamento_id = fields.Many2one('erciprojects.departamento', string='Departamento')
    proyecto_ids = fields.Many2many('erciprojects.proyecto', string='Proyectos')


    @api.constrains('fechaNacimiento')
    def _check_mayor_de_edad(self):
        for empleado in self:
            hoy = date.today()
            diferencia = relativedelta(hoy, empleado.fechaNacimiento)
            if (diferencia.years < 18):
                raise exceptions.ValidationError("El empleado no puede ser menor de edad")

    @api.constrains('dniEmpleado')
    def _check_dni(self):
        for empleado in self:
            okDNI = validar_dni(empleado.dniEmpleado)
            if (not okDNI):
                raise exceptions.ValidationError("El DNI introducido no es correcto")


class Proyecto(models.Model):
    _name = 'erciprojects.proyecto'
    _description = 'Define los atributos de un proyecto'
    _rec_name = 'nombreProyecto'

    nombreProyecto = fields.Char(string='Nombre proyecto', required=True)
    tipoProyecto = fields.Selection([('f', 'Front-End'),('b', 'Back-End')], required=True, help='Tipo de proyecto')
    descripcionProyecto = fields.Text(string='Descripción del proyecto')
    fechaInicio = fields.Date(string='Fecha inicio', required=True)
    fechaFin = fields.Date(string='Fecha fin', required=True)

    # Relación entre tablas
    empleado_ids = fields.Many2many('erciprojects.empleado', string='Empleados')

    ########################
    # Validación de fechas #
    ########################

    # Validar fecha de inicio
    @api.constrains('fechaInicio')
    def _checkFechaInicio(self):
        hoy = date.today()
        for proyecto in self:
            if (proyecto.fechaInicio < hoy):
                raise exceptions.ValidationError("La fecha de inicio debe ser mayor a la fecha actual")

    # Validar fecha inicio y fin de proyecto
    @api.constrains('fechaInicio', 'fechaFin')
    def _checkFechasProyecto(self):
        for proyecto in self:
            if (proyecto.fechaFin < proyecto.fechaInicio):
                raise exceptions.ValidationError("La fecha de fin debe ser mayor a la de inicio")

# class erciprojects(models.Model):
#     _name = 'erciprojects.erciprojects'
#     _description = 'erciprojects.erciprojects'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

