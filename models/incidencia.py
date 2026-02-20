from odoo import api, fields, models


class Incidencia(models.Model):
    _name = "incidencias.incidencia"
    _description = "Incidencia interna"
    _order = "priority desc, create_date desc"

    name = fields.Char(string="Referencia", default="Nuevo", readonly=True, copy=False)
    titulo = fields.Char(string="Título", required=True)
    description = fields.Text(string="Descripción")

    tipo_id = fields.Many2one("incidencias.tipo", string="Tipo", required=True)

    priority = fields.Selection(
        [("0", "Baja"), ("1", "Media"), ("2", "Alta"), ("3", "Crítica")],
        string="Prioridad",
        default="1",
        required=True,
    )

    state = fields.Selection(
        [("new", "Nueva"), ("in_progress", "En proceso"), ("done", "Resuelta"), ("cancel", "Cancelada")],
        string="Estado",
        default="new",
        required=True,
    )

    user_id = fields.Many2one("res.users", string="Responsable", default=lambda self: self.env.user)
    date_open = fields.Datetime(string="Fecha apertura", default=fields.Datetime.now, required=True)
    date_close = fields.Datetime(string="Fecha cierre")

    image_1920 = fields.Image(string="Imagen")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "Nuevo") == "Nuevo":
                vals["name"] = self.env["ir.sequence"].next_by_code("incidencias.incidencia") or "INC"
        return super().create(vals_list)

    # Botones
    def action_start(self):
        self.write({"state": "in_progress"})

    def action_done(self):
        self.write({"state": "done", "date_close": fields.Datetime.now()})

    def action_cancel(self):
        self.write({"state": "cancel"})

    def action_reset_to_new(self):
        self.write({"state": "new", "date_close": False})