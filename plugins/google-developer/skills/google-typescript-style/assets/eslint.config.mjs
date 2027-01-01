// Not from Google: an approximation of the TypeScript Style Guide as ESLint rules.
// Needs eslint, @eslint/js, typescript-eslint, eslint-config-prettier and TypeScript 6.0.x.
import js from '@eslint/js';
import prettier from 'eslint-config-prettier';
import {defineConfig} from 'eslint/config';
import tseslint from 'typescript-eslint';

const banned = (selector, message) => ({selector, message});

export default defineConfig(
  {
    files: ['**/*.ts', '**/*.tsx'],
    extends: [js.configs.recommended, tseslint.configs.recommendedTypeChecked, prettier],
    languageOptions: {parserOptions: {projectService: true}},
    rules: {
      // Must come after eslint-config-prettier, which turns it off.
      curly: ['error', 'multi-line'],
      eqeqeq: ['error', 'always', {null: 'ignore'}],
      'no-var': 'error',
      'prefer-const': 'error',
      'one-var': ['error', 'never'],
      'func-style': ['error', 'declaration', {allowTypeAnnotation: true}],
      'prefer-arrow-callback': 'error',
      'prefer-rest-params': 'error',
      'prefer-spread': 'error',
      'default-case': 'error',
      'default-case-last': 'error',
      'no-fallthrough': 'error',
      'guard-for-in': 'error',
      'no-prototype-builtins': 'off', // the guide uses obj.hasOwnProperty
      'no-multi-str': 'error',
      'no-new-wrappers': 'error',
      'no-object-constructor': 'error',
      'no-eval': 'error',
      'no-new-func': 'error',
      'no-debugger': 'error',
      'no-extend-native': 'error',
      '@typescript-eslint/array-type': ['error', {default: 'array-simple'}],
      '@typescript-eslint/consistent-type-assertions': [
        'error',
        {assertionStyle: 'as', objectLiteralTypeAssertions: 'never'},
      ],
      '@typescript-eslint/consistent-type-definitions': ['error', 'interface'],
      '@typescript-eslint/consistent-type-exports': 'error',
      '@typescript-eslint/explicit-member-accessibility': [
        'error',
        {accessibility: 'no-public', overrides: {parameterProperties: 'off'}},
      ],
      '@typescript-eslint/parameter-properties': ['error', {prefer: 'parameter-property'}],
      '@typescript-eslint/prefer-readonly': 'error',
      '@typescript-eslint/no-namespace': 'error',
      '@typescript-eslint/no-require-imports': 'error',
      '@typescript-eslint/no-useless-constructor': 'error',
      '@typescript-eslint/no-wrapper-object-types': 'error',
      '@typescript-eslint/no-inferrable-types': 'error',
      '@typescript-eslint/no-explicit-any': 'error',
      '@typescript-eslint/no-non-null-assertion': 'warn', // allowed with a stated reason
      '@typescript-eslint/only-throw-error': 'error',
      '@typescript-eslint/prefer-promise-reject-errors': 'error',
      // Unit tests may use @ts-expect-error: override this for test files if needed.
      '@typescript-eslint/ban-ts-comment': [
        'error',
        {'ts-expect-error': true, 'ts-ignore': true, 'ts-nocheck': true},
      ],
      'no-restricted-syntax': [
        'error',
        banned('ExportDefaultDeclaration', 'Use named exports.'),
        banned("ExportNamedDeclaration > VariableDeclaration[kind='let']", 'No export let.'),
        banned('TSEnumDeclaration[const=true]', 'Use a plain enum.'),
        banned('PrivateIdentifier', 'Use TypeScript private, not #private.'),
        banned('TSImportType', 'Use import type, not import() in a type.'),
        banned(":matches(CallExpression, NewExpression)[callee.name='Array']", 'Use [] or Array.from.'),
        banned("UnaryExpression[operator='+']", 'Use Number() and check the result.'),
        banned("CallExpression[callee.name='parseFloat']", 'Use Number() and check the result.'),
        banned("CallExpression[callee.name='Error']", 'Use new Error().'),
      ],
    },
  },
);
