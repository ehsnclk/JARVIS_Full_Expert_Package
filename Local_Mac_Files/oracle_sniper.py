import os
import time
import requests
import subprocess

def send_telegram_message(message):
    try:
        env_file = os.path.expanduser("~/.hermes/.env")
        token = None
        chat_id = "1118121663"
        if os.path.exists(env_file):
            with open(env_file, 'r') as f:
                for line in f:
                    if line.startswith("TELEGRAM_BOT_TOKEN="):
                        token = line.strip().split("=")[1].strip("'\"")
                        break
        if token:
            requests.post(
                f"https://api.telegram.org/bot{token}/sendMessage",
                data={"chat_id": chat_id, "text": message}
            )
    except Exception as e:
        print("Telegram error:", e)

def launch_instance():
    # Since writing the full oci python sdk code is complex without exact params, 
    # we will use the user's previously created jarvis-server to extract the compartment ID and subnet ID.
    import oci
    config = oci.config.from_file()
    compute_client = oci.core.ComputeClient(config)
    network_client = oci.core.VirtualNetworkClient(config)
    
    compartment_id = config["tenancy"]
    
    # We will search for availability domains
    identity_client = oci.identity.IdentityClient(config)
    ads = identity_client.list_availability_domains(compartment_id).data
    ad_names = [ad.name for ad in ads]
    
    # Get Subnet
    subnets = network_client.list_subnets(compartment_id).data
    if not subnets:
        print("No subnets found!")
        return False
    subnet_id = subnets[0].id
    
    # Get Image (Ubuntu 24.04 ARM)
    images = compute_client.list_images(
        compartment_id, 
        operating_system="Canonical Ubuntu", 
        shape="VM.Standard.A1.Flex"
    ).data
    image_id = None
    for img in images:
        if "24.04" in img.display_name:
            image_id = img.id
            break
    if not image_id:
        image_id = images[0].id
        
    print(f"Target Subnet: {subnet_id}")
    print(f"Target Image: {image_id}")
    
    launch_details = oci.core.models.LaunchInstanceDetails(
        compartment_id=compartment_id,
        shape="VM.Standard.A1.Flex",
        shape_config=oci.core.models.LaunchInstanceShapeConfigDetails(
            ocpus=4,
            memory_in_gbs=24
        ),
        display_name="jarvis-arm-server",
        availability_domain=ad_names[0], # Trying AD-1 first
        source_details=oci.core.models.InstanceSourceViaImageDetails(
            image_id=image_id
        ),
        create_vnic_details=oci.core.models.CreateVnicDetails(
            subnet_id=subnet_id,
            assign_public_ip=True
        )
    )
    
    success = False
    
    for ad_name in ad_names:
        launch_details.availability_domain = ad_name
        try:
            print(f"Trying to launch in {ad_name}...")
            response = compute_client.launch_instance(launch_details)
            print("SUCCESS! Instance launching.")
            send_telegram_message(f"🚨🚨 EFENDİM! ZAFER! 🚨🚨\n\n4 Çekirdekli Canavar ARM sunucu ({ad_name}) bölgesinde yakalandı ve şu an kuruluyor!!\n\nOracle paneline girip 'jarvis-arm-server' adlı yeni sunucunuzu görebilirsiniz!")
            success = True
            break
        except oci.exceptions.ServiceError as e:
            if e.status == 500 and "Out of host capacity" in e.message:
                print(f"Out of capacity in {ad_name}")
            else:
                print(f"Error in {ad_name}: {e.message}")
                
    return success

def main():
    print("Sniper Bot Starting...")
    send_telegram_message("🎯 Sniper Bot Devrede: Büyük ARM sunucusunu avlamak için radar çalıştırıldı. 7/24 Oracle Frankfurt'u izliyorum. Birisi sildiği an yakalayacağım!")
    
    while True:
        success = launch_instance()
        if success:
            print("Successfully launched instance. Exiting.")
            break
        print("Waiting 60 seconds before next attempt...")
        time.sleep(60)

if __name__ == "__main__":
    main()
