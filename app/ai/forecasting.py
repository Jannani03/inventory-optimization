def simple_forecast(df, material_id):
    material_data = df[df["material_id"] == material_id]

    if material_data.empty:
        return 0

    return material_data["demand"].mean()