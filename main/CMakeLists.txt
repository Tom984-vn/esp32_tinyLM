# set(espdl_dir "D:/esp-dl-3.2.0/esp-dl")
# Nhúng các tiện ích của esp-dl (quan trọng để dùng lệnh target_add_aligned_binary_data)
# include(${espdl_dir}/fbs_loader/cmake/utilities.cmake)

idf_component_register(
    SRCS "hello_world_main.cpp"
    INCLUDE_DIRS "."
    PRIV_REQUIRES esp-dl
)