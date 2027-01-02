# Changelog

## [0.2.1](https://github.com/DevSecNinja/home-assistant-ovapi/compare/v0.2.0...v0.2.1) (2027-01-02)


### Bug Fixes

* **deps:** pin HA's bluetooth requirements in the minimum test group ([#110](https://github.com/DevSecNinja/home-assistant-ovapi/issues/110)) ([65fbec9](https://github.com/DevSecNinja/home-assistant-ovapi/commit/65fbec949d2d88fcf187c83a16c79fe59b063036))

## [0.2.0](https://github.com/DevSecNinja/home-assistant-ovapi/compare/v0.1.0...v0.2.0) (2027-01-01)


### ⚠ BREAKING CHANGES

* require Home Assistant 2026.11.0 or newer ([#103](https://github.com/DevSecNinja/home-assistant-ovapi/issues/103))

### Features

* require Home Assistant 2026.11.0 or newer ([#103](https://github.com/DevSecNinja/home-assistant-ovapi/issues/103)) ([01d1930](https://github.com/DevSecNinja/home-assistant-ovapi/commit/01d1930a30e6e83f0de12d621015d5935d7ac1d1))


### Bug Fixes

* **ci:** drop the workflow-level write grant from config-sync ([#81](https://github.com/DevSecNinja/home-assistant-ovapi/issues/81)) ([76cf41d](https://github.com/DevSecNinja/home-assistant-ovapi/commit/76cf41de9c9ae8c57f3371de85a45860eab8d7b6))
* **ci:** let Renovate track the hassfest and HACS action pins ([#105](https://github.com/DevSecNinja/home-assistant-ovapi/issues/105)) ([9f6a366](https://github.com/DevSecNinja/home-assistant-ovapi/commit/9f6a366ad2943e4536b0c5f7b559ce0b7409c4e8))
* **deps:** override pillow and uv floors in the test harness ([#95](https://github.com/DevSecNinja/home-assistant-ovapi/issues/95)) ([2f78f75](https://github.com/DevSecNinja/home-assistant-ovapi/commit/2f78f753032030c14cb7d66673841eeee43a55a8))

## 0.1.0 (2026-11-08)


### Features

* add native stop-name selection with bounded setup requests ([335f5d5](https://github.com/DevSecNinja/home-assistant-ovapi/commit/335f5d54bdbaaee0ad3f0092b76bc9cc0b03a39a))
* add passive favourite configuration and source health sensors ([0e484c7](https://github.com/DevSecNinja/home-assistant-ovapi/commit/0e484c74383f2dddfa38e7adb3048f962eca657f))
* add passive favourite configuration and source health sensors ([dde2c11](https://github.com/DevSecNinja/home-assistant-ovapi/commit/dde2c117db5a1175b6482e7a638d8f2399291f94))
* add retention-safe OVAPI Home Assistant integration ([42cc323](https://github.com/DevSecNinja/home-assistant-ovapi/commit/42cc3232ce435a35310204f6017a814c027205c9))
* add retention-safe OVAPI Home Assistant integration ([558fc31](https://github.com/DevSecNinja/home-assistant-ovapi/commit/558fc31860c80af2af64d8f9abcf4e14335b2d4f))
* add transport filters and improve favourite onboarding ([dc70075](https://github.com/DevSecNinja/home-assistant-ovapi/commit/dc70075218a78a133d645f4e808afe9f4a67668e))
* add transport filters and improve favourite onboarding ([aa1104d](https://github.com/DevSecNinja/home-assistant-ovapi/commit/aa1104d866fbfbbdf0db021e09236de1a85a5048))
* combine existing OVAPI favourites into one board ([a1edd74](https://github.com/DevSecNinja/home-assistant-ovapi/commit/a1edd74d26f52e64c6b185440a4c0360c6146298))
* combine existing OVAPI favourites into one board ([c539828](https://github.com/DevSecNinja/home-assistant-ovapi/commit/c539828d828ace3cd28b0062d60aaded855b3e01))
* select OVAPI stops by town and name ([696a326](https://github.com/DevSecNinja/home-assistant-ovapi/commit/696a32698aaf867b34a9bf996d751bf432f2efe7))


### Bug Fixes

* address stop-picker review findings ([fdb19c9](https://github.com/DevSecNinja/home-assistant-ovapi/commit/fdb19c96c3f8e70d8ad2fd31da758b1cd7be6dfd))
* **ci:** satisfy reusable lint permission contract ([b87b1a6](https://github.com/DevSecNinja/home-assistant-ovapi/commit/b87b1a6dc4c3cc7eebbe5ee16bff2725471a28e2))
* declare entry-only setup and record delivery evidence ([55b0839](https://github.com/DevSecNinja/home-assistant-ovapi/commit/55b0839918a6c31bc9ea982d486af9092c7c6682))
* honor full Retry-After delay after slow responses ([0ffe09a](https://github.com/DevSecNinja/home-assistant-ovapi/commit/0ffe09a13aa32355f3877b33172557a2d2d04cbc))
* integrate reviewed stop-picker capacity corrections ([2dc6055](https://github.com/DevSecNinja/home-assistant-ovapi/commit/2dc6055f2df878f4e646ca278ed4906292040f5a))
* preserve stop replacement capacity and verify bilingual setup ([2442d39](https://github.com/DevSecNinja/home-assistant-ovapi/commit/2442d3941ccc60622e282e9bfa47b526f70036d6))
* reconcile favourite onboarding with merged main ([928b9a9](https://github.com/DevSecNinja/home-assistant-ovapi/commit/928b9a952914959a27f1d1f6b4ca15cd2a66ee40))
* require independent credit for every replacement target claimant ([62473ca](https://github.com/DevSecNinja/home-assistant-ovapi/commit/62473cac9a4564e743c6ab459c9f222bd1852bf2))
* scope stop validation errors to the awaited batch ([2f0b2de](https://github.com/DevSecNinja/home-assistant-ovapi/commit/2f0b2de28fbc173c5d2cf907ba00274fdeee7b0e))
* use native URL placeholders in onboarding translations ([c56f47a](https://github.com/DevSecNinja/home-assistant-ovapi/commit/c56f47a483102c936259e1a23cc8848c98b415e5))


### Miscellaneous Chores

* release 0.1.0 ([1ca4463](https://github.com/DevSecNinja/home-assistant-ovapi/commit/1ca44630f3d7e052c98a93872026bfb47abb4a3b))
