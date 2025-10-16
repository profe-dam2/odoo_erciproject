# -*- coding: utf-8 -*-

from odoo import models, fields, api

class Departamento(models.Model):
    _name = 'erciprojects.departamento'
    _description = 'Define los atributos de un dpto'

    # Atributos
    nombreDpto = fields.Char(string='Nombre departamento', required=True)

    # Relación entre tablas
    empleado_ids = fields.One2many('erciprojects.empleado', 'departamento_id', string = 'Empleados')

class Empleado(models.Model): 
    _name = 'erciprojects.empleado'
    _description = 'Define los atributos de un empleado'

    # Atributos
    dniEmpleado = fields.Char(string='DNI', required=True)
    nombreEmpleado = fields.Char(string='Nombre', required=True)
    fechaNacimiento = fields.Date(string='Fecha de nacimiento', required=True, default=fields.Date.today)
    direccion = fields.Char(string = 'Dirección')

    # Relación entre tablas
    departamento_id = fields.Many2one('erciprojects.departamento', string='Departamento')
    proyecto_ids = fields.Many2many('erciprojects.proyecto', string='Proyectos')

class Proyecto(models.Model):
    _name = 'erciprojects.proyecto'
    _description = 'Define los atributos de un proyecto'

    # Atributos
    nombreProyecto = fields.Char(string='Nombre proyecto', required=True)
    tipoProyecto = fields.Selection([('f', 'Front-End'),('b', 'Back-End')], required=True, help='Tipo de proyecto')
    descripcionProyecto = fields.Text(string='Descripción del proyecto')

    # Relación entre tablas
    empleado_ids = fields.Many2many('erciprojects.empleado', string='Empleados')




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

