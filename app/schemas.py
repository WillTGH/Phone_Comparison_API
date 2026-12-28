from pydantic import BaseModel, ConfigDict

class PhoneDetailed(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    phone_name: str | None
    release_date: str | None
    network: str | None
    body: str | None
    weight: str | None
    build: str | None
    sim: str | None
    body_other: str | None
    display_type: str | None
    size: str | None
    resolution: str | None
    protection: str | None
    display_other: str | None
    os: str | None
    chipset: str | None
    cpu: str | None
    gpu: str | None
    card_slot: str | None
    internal: str | None
    memory_other: str | None
    main_module: str | None
    main_features: str | None
    main_video: str | None
    selfie_module: str | None
    selfie_features: str | None
    selfie_video: str | None
    jack_3_5mm: str | None
    wlan: str | None
    bluetooth: str | None
    positioning: str | None
    nfc: str | None
    radio: str | None
    usb: str | None
    sensors: str | None
    features_other: str | None
    battery_type: str | None
    colors: str | None
    models: str | None
    sar: str | None
    price: str | None

class PhoneSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    phone_name: str | None
    release_date: str | None
    network: str | None
    body: str | None
    weight: str | None
    build: str | None
    sim: str | None
    os: str | None
    size: str | None
    cpu: str | None
    battery_type: str | None
    usb: str | None

    model_config = ConfigDict(from_attributes=True)

    id: int
    phone_name: str | None