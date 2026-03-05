import asyncio
from database.database import async_session_maker
from services.vpn_service import VPNService


async def sync_existing_keys():
    """Sync existing keys from x-ui to database"""
    print("Starting synchronization with x-ui...")
    
    async with async_session_maker() as session:
        vpn_service = VPNService(session)
        
        try:
            result = await vpn_service.sync_keys_from_xui()
            
            if "error" in result:
                print(f"❌ Sync error: {result['error']}")
            else:
                print(f"✅ Sync completed:")
                print(f"   Updated: {result['synced']}")
                print(f"   Created: {result['created']}")
                print(f"   Total: {result['total']}")
                
        except Exception as e:
            print(f"❌ Sync failed: {e}")
        
        await vpn_service.close()


if __name__ == "__main__":
    asyncio.run(sync_existing_keys())
