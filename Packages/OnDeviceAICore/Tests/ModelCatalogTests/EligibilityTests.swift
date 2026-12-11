import ModelCatalog
import Testing

struct EligibilityTests {
    private let model: CatalogModel

    init() throws {
        model = try #require(decodeCatalog(CatalogFixture().data).models.first)
    }

    private func device(memoryGB: Int) throws -> SupportedDevice {
        let fixture = CatalogFixture(devices: [DeviceFixture(memoryGB: memoryGB).json])
        return try #require(decodeCatalog(fixture.data).devices.first)
    }

    @Test func `a device with more memory than required is eligible`() {
        #expect(decideEligibility(of: model, deviceMemoryBytes: 8_589_934_592) == .eligible)
    }

    @Test func `a device with exactly the required memory is eligible`() {
        #expect(decideEligibility(of: model, deviceMemoryBytes: model.minimumMemoryBytes) == .eligible)
    }

    @Test func `a device one byte short reports the required memory`() {
        let verdict = decideEligibility(of: model, deviceMemoryBytes: model.minimumMemoryBytes - 1)
        #expect(verdict == .insufficientMemory(requiredBytes: 4_831_838_208))
    }

    @Test func `a listed device runs a model when its nominal memory covers the requirement`() throws {
        #expect(try device(memoryGB: 6).canRun(model))
        #expect(try !device(memoryGB: 4).canRun(model))
    }
}
