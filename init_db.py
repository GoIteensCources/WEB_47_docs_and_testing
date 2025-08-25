import asyncio
from settings import async_engine, Base, async_session
from models.notes import Note


async def create_bd():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)


async def insert_data():
    async with async_session() as sess:
        n1 = Note(name="Make homework", description="theme 25")
        n2 = Note(name="go to shop", description="bread, milk")

        sess.add_all([n1, n2])
        await sess.commit()


async def main():
    await create_bd()
    print("database created")

    await insert_data()
    print("data inserted")


if __name__ == "__main__":
    asyncio.run(main())
