from odoo import fields, models


class IncidenciaTipo(models.Model):
    _name = "incidencias.tipo"
    _description = "Tipo de incidencia"

    name = fields.Char(string="Nombre", required=True)
    active = fields.Boolean(default=True)
    description = fields.Text(string="Descripción")