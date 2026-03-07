"""
Comprehensive database connection test.
Tests: async Motor, sync pymongo, GridFS, user CRUD, and index creation.
"""
import asyncio
from dotenv import load_dotenv
load_dotenv()

PASS = "[PASS]"
FAIL = "[FAIL]"

async def run_tests():
    results = []

    # ── 1. Async Motor connection ────────────────────────────────────
    print("\n[1] Testing async Motor connection...")
    try:
        from app.db.database import async_client, async_db, users_collection, scans_collection
        info = await async_client.server_info()
        print(f"    {PASS} Motor connected — MongoDB v{info['version']}")
        results.append(True)
    except Exception as e:
        print(f"    {FAIL} Motor failed: {e}")
        results.append(False)

    # ── 2. Sync pymongo connection ───────────────────────────────────
    print("\n[2] Testing sync pymongo connection...")
    try:
        from app.db.database import sync_client, sync_db
        info = sync_client.server_info()
        print(f"    {PASS} pymongo connected — MongoDB v{info['version']}")
        results.append(True)
    except Exception as e:
        print(f"    {FAIL} pymongo failed: {e}")
        results.append(False)

    # ── 3. Index creation ────────────────────────────────────────────
    print("\n[3] Testing index creation (init_db)...")
    try:
        from app.db.database import init_db
        await init_db()
        results.append(True)
    except Exception as e:
        print(f"    {FAIL} init_db failed: {e}")
        results.append(False)

    # ── 4. User write + read ─────────────────────────────────────────
    print("\n[4] Testing user write/read...")
    try:
        from app.db.database import users_collection
        test_email = "_test_conncheck@skinai.internal"
        # Clean up any leftover
        await users_collection.delete_many({"email": test_email})
        # Insert
        res = await users_collection.insert_one({"email": test_email, "name": "Test"})
        # Read back
        doc = await users_collection.find_one({"_id": res.inserted_id})
        assert doc["email"] == test_email
        # Clean up
        await users_collection.delete_one({"_id": res.inserted_id})
        print(f"    {PASS} User write/read OK")
        results.append(True)
    except Exception as e:
        print(f"    {FAIL} User write/read failed: {e}")
        results.append(False)

    # ── 5. GridFS image storage ──────────────────────────────────────
    print("\n[5] Testing GridFS image storage...")
    try:
        from app.db.database import fs
        fake_img = b"\xff\xd8\xff" + b"\x00" * 100  # fake JPEG bytes
        file_id = fs.put(fake_img, filename="test_gridfs.jpg", content_type="image/jpeg")
        retrieved = fs.get(file_id).read()
        assert retrieved == fake_img
        fs.delete(file_id)
        print(f"    {PASS} GridFS store/retrieve/delete OK")
        results.append(True)
    except Exception as e:
        print(f"    {FAIL} GridFS failed: {e}")
        results.append(False)

    # ── Summary ──────────────────────────────────────────────────────
    passed = sum(results)
    total  = len(results)
    print(f"\n{'='*40}")
    print(f"  Results: {passed}/{total} tests passed")
    if passed == total:
        print(f"  *** All database tests PASSED! ***")
    else:
        print(f"  [WARNING] Some tests failed. Check output above.")
    print(f"{'='*40}\n")

asyncio.run(run_tests())
