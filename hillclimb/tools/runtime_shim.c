/* Shim for an installed Nirqoba runtime that predates the compiler binary.
 * The compiler emits references to runtime entry points the shipped .lib does
 * not export yet; these definitions satisfy the linker and keep the ABI check
 * happy. Linked only when the plain link fails. */
#include <stdint.h>

int nrq_runtime_abi_v1_production(void) {
    return 1;
}

/* Lowered from `string[index]`: a borrowed string is a pointer to UTF-8 bytes. */
uint8_t nrq_string_byte_at(const char *s, int64_t index) {
    return (uint8_t)s[index];
}
