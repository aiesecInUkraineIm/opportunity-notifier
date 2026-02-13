from aiogram import Dispatcher

from .start import router as start_router
from .test import router as test_router
from handlers.main_menu.register import router as register_router
from handlers.main_menu.menu import router as menu_router
from handlers.main_menu.report import router as report_router
from handlers.main_menu.review import router as review_router
from handlers.op.op_menu import router as op_menu_router
from handlers.op.all_ops import router as all_ops_router
from handlers.op.see_op import router as see_op_router
from handlers.op.save_op import router as save_op_router
from handlers.op.see_saved_ops import router as see_saved_ops_router
from handlers.op.show_saved_op import router as show_saved_op_router
from handlers.op.delete_saved_op import router as delete_saved_ops_router
from handlers.more_info.more_info import router as more_info_router
from handlers.more_info.show_more_info_about import router as more_info_about_router
from handlers.op.filters.ops_v_filters import router as ops_v_filters_router
from handlers.op.filters.filter import router as filter_router
from handlers.op.filters.save_filter_to_db import router as save_filter_to_db_router
from handlers.op.filters.search_v_filters import router as search_v_filters_router
from handlers.op.filters.show_filtered_op import router as show_filtered_ops_router

def all_handlers(dp: Dispatcher):
    dp.include_router(start_router)
    dp.include_router(test_router)
    dp.include_router(register_router)
    dp.include_router(menu_router)
    dp.include_router(report_router)
    dp.include_router(review_router)
    dp.include_router(op_menu_router)
    dp.include_router(all_ops_router)
    dp.include_router(see_op_router)
    dp.include_router(save_op_router)
    dp.include_router(see_saved_ops_router)
    dp.include_router(show_saved_op_router)
    dp.include_router(delete_saved_ops_router)
    dp.include_router(more_info_router)
    dp.include_router(more_info_about_router)
    dp.include_router(ops_v_filters_router)
    dp.include_router(filter_router)
    dp.include_router(save_filter_to_db_router)
    dp.include_router(search_v_filters_router)
    dp.include_router(show_filtered_ops_router)
