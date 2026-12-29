Last updated: 2026-12-22

# مكتبة hexdb للغة APL

مكتبة hexdb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hexdb`.

## التثبيت

```
عمار مكتبة تحميل hexdb
```

أو من داخل مشروعك:

```apl
استورد hexdb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hexdb`، فلازم تكون متسطبة:

```
pip install hexdb
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 58، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_موجة_ثالثة_تدفق` | `hexdb.Stream` | دالة |
| `باي_موجة_ثالثة_تدفق_استهلك` | `hexdb.Stream.consume` | دالة |
| `باي_موجة_ثالثة_تدفق_اقرأ` | `hexdb.Stream.read` | دالة |
| `باي_موجة_ثالثة_تدفق_بوبليش` | `hexdb.Stream.publish` | دالة |
| `باي_موجة_ثالثة_تدفق_كوميت` | `hexdb.Stream.commit` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون` | `hexdb.Tessellation` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_أدرج` | `hexdb.Tessellation.insert` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_أدرج_كثير` | `hexdb.Tessellation.insert_many` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_اجريجات` | `hexdb.Tessellation.aggregate` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_احذف` | `hexdb.Tessellation.delete` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_احذف_وهير` | `hexdb.Tessellation.delete_where` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_باتش` | `hexdb.Tessellation.patch` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_جلب` | `hexdb.Tessellation.get` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_حدّث_وهير` | `hexdb.Tessellation.update_where` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_ديتوكينيز` | `hexdb.Tessellation.detokenize` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_ريبلاك` | `hexdb.Tessellation.replace` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_عدد` | `hexdb.Tessellation.count` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_كرر` | `hexdb.Tessellation.iterate` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_كويري` | `hexdb.Tessellation.query` | دالة |
| `باي_موجة_ثالثة_تيسيلاتيون_وبسيرت` | `hexdb.Tessellation.upsert` | دالة |
| `باي_موجة_ثالثة_فيليس` | `hexdb.Files` | دالة |
| `باي_موجة_ثالثة_فيليس_إنشاء` | `hexdb.Files.create` | دالة |
| `باي_موجة_ثالثة_فيليس_اقرأ_مدى` | `hexdb.Files.read_range` | دالة |
| `باي_موجة_ثالثة_فيليس_بورج` | `hexdb.Files.purge` | دالة |
| `باي_موجة_ثالثة_فيليس_تراش` | `hexdb.Files.trash` | دالة |
| `باي_موجة_ثالثة_فيليس_ثومبنيل` | `hexdb.Files.thumbnail` | دالة |
| `باي_موجة_ثالثة_فيليس_حالة` | `hexdb.Files.stat` | دالة |
| `باي_موجة_ثالثة_فيليس_دونلود` | `hexdb.Files.download` | دالة |
| `باي_موجة_ثالثة_فيليس_دونلود_إلى` | `hexdb.Files.download_to` | دالة |
| `باي_موجة_ثالثة_فيليس_ريستور` | `hexdb.Files.restore` | دالة |
| `باي_موجة_ثالثة_فيليس_ريستور_فيرسيون` | `hexdb.Files.restore_version` | دالة |
| `باي_موجة_ثالثة_فيليس_ريكستراكت` | `hexdb.Files.reextract` | دالة |
| `باي_موجة_ثالثة_فيليس_سيرتش` | `hexdb.Files.search` | دالة |
| `باي_موجة_ثالثة_فيليس_فيرسيونس` | `hexdb.Files.versions` | دالة |
| `باي_موجة_ثالثة_فيليس_قائمة` | `hexdb.Files.list` | دالة |
| `باي_موجة_ثالثة_فيليس_وبلود` | `hexdb.Files.upload` | دالة |
| `باي_موجة_ثالثة_كونيكتيون_وري_بارس_كونيكتيون_وري` | `hexdb.connection_uri.parse_connection_uri` | دالة |
| `باي_موجة_ثالثة_كونيكتيون_وري_كونيكتيون_وري` | `hexdb.connection_uri.ConnectionUri` | دالة |
| `باي_موجة_ثالثة_كونيكتيون_وري_هل_كونيكتيون_وري` | `hexdb.connection_uri.is_connection_uri` | دالة |
| `باي_موجة_ثالثة_هيكس_DB` | `hexdb.HexDB` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_بورج_ديليتيس` | `hexdb.HexDB.purge_deletes` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_تدفق` | `hexdb.HexDB.stream` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_ترانساكتيون` | `hexdb.HexDB.transaction` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_تشانجيس` | `hexdb.HexDB.changes` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_تيسيلاتيون` | `hexdb.HexDB.tessellation` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_تيسيلاتيونس` | `hexdb.HexDB.tessellations` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_جرافقل` | `hexdb.HexDB.graphql` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_خطأ` | `hexdb.HexDBError` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_ديليتيس` | `hexdb.HexDB.deletes` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_ريستور_ديليتيس` | `hexdb.HexDB.restore_deletes` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_ريكويست` | `hexdb.HexDB.request` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_ريكويست_راو` | `hexdb.HexDB.request_raw` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_ستاتوس` | `hexdb.HexDB.status` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_شغّل_فونكتيون` | `hexdb.HexDB.run_function` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_فيليس` | `hexdb.HexDB.files` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_لوجاوت` | `hexdb.HexDB.logout` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_لوجين` | `hexdb.HexDB.login` | دالة |
| `باي_موجة_ثالثة_هيكس_DB_هيلث` | `hexdb.HexDB.health` | دالة |
| `باي_موجة_ثالثة_PART` | `hexdb.PART` | ثابت |
| `باي_موجة_ثالثة_ريسومابل_FROM` | `hexdb.RESUMABLE_FROM` | ثابت |
