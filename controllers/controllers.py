# -*- coding: utf-8 -*-
# from odoo import http


# class Erciprojects(http.Controller):
#     @http.route('/erciprojects/erciprojects', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/erciprojects/erciprojects/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('erciprojects.listing', {
#             'root': '/erciprojects/erciprojects',
#             'objects': http.request.env['erciprojects.erciprojects'].search([]),
#         })

#     @http.route('/erciprojects/erciprojects/objects/<model("erciprojects.erciprojects"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('erciprojects.object', {
#             'object': obj
#         })

