/// <reference path="./jsx.d.ts" />

declare module 'react' {
  export = React;
  export as namespace React;
  
  namespace React {
    type ReactNode = 
      | ReactElement
      | ReactElement<any, any>
      | string
      | number
      | boolean
      | null
      | undefined
      | Iterable<ReactNode>
      | ReactNodeArray
      | Element;
    
    interface ReactNodeArray extends Array<ReactNode> {}
    
    interface ReactElement<P = any, T extends string | JSXElementConstructor<any> = string | JSXElementConstructor<any>> {
      type: T;
      props: P;
      key: Key | null;
    }
    
    type JSXElementConstructor<P> = ((props: P) => ReactElement<any, any> | null) | (new (props: P) => Component<any, any>);
    
    type Key = string | number;
    
    interface RefObject<T> {
      readonly current: T | null;
    }
    
    type Ref<T> = RefCallback<T> | RefObject<T> | null;
    type RefCallback<T> = (instance: T | null) => void;
    
    interface Component<P = {}, S = {}> {
      render(): ReactNode;
      props: Readonly<P>;
      state: Readonly<S>;
      setState<K extends keyof S>(
        state: ((prevState: Readonly<S>, props: Readonly<P>) => Pick<S, K> | S | null) | (Pick<S, K> | S | null),
        callback?: () => void
      ): void;
      forceUpdate(callback?: () => void): void;
    }
    
    interface FunctionComponent<P = {}> {
      (props: P, context?: any): ReactElement<any, any> | null;
      displayName?: string;
    }
    
    type FC<P = {}> = FunctionComponent<P>;
    
    interface SVGProps<T> extends SVGAttributes<T>, ClassAttributes<T> {}
    
    interface SVGAttributes<T> extends AriaAttributes, DOMAttributes<T> {
      className?: string;
      color?: string;
      height?: number | string;
      id?: string;
      lang?: string;
      max?: number | string;
      media?: string;
      method?: string;
      min?: number | string;
      name?: string;
      style?: CSSProperties;
      target?: string;
      type?: string;
      width?: number | string;
      role?: string;
      tabIndex?: number;
      crossOrigin?: 'anonymous' | 'use-credentials' | '';
      accentHeight?: number | string;
      accumulate?: 'none' | 'sum';
      additive?: 'replace' | 'sum';
      alignmentBaseline?: 'auto' | 'baseline' | 'before-edge' | 'text-before-edge' | 'middle' | 'central' | 'after-edge' | 'text-after-edge' | 'ideographic' | 'alphabetic' | 'hanging' | 'mathematical' | 'inherit';
      allowReorder?: 'no' | 'yes';
      alphabetic?: number | string;
      amplitude?: number | string;
      arabicForm?: 'initial' | 'medial' | 'terminal' | 'isolated';
      ascent?: number | string;
      attributeName?: string;
      attributeType?: string;
      autoReverse?: boolean;
      azimuth?: number | string;
      baseFrequency?: number | string;
      baselineShift?: number | string;
      baseProfile?: number | string;
      bbox?: number | string;
      begin?: number | string;
      bias?: number | string;
      by?: number | string;
      calcMode?: number | string;
      capHeight?: number | string;
      clip?: number | string;
      clipPath?: string;
      clipPathUnits?: number | string;
      clipRule?: number | string;
      colorInterpolation?: number | string;
      colorInterpolationFilters?: 'auto' | 'sRGB' | 'linearRGB' | 'inherit';
      colorProfile?: number | string;
      colorRendering?: number | string;
      contentScriptType?: number | string;
      contentStyleType?: number | string;
      cursor?: number | string;
      cx?: number | string;
      cy?: number | string;
      d?: string;
      decelerate?: number | string;
      descent?: number | string;
      diffuseConstant?: number | string;
      direction?: number | string;
      display?: number | string;
      divisor?: number | string;
      dominantBaseline?: number | string;
      dur?: number | string;
      dx?: number | string;
      dy?: number | string;
      edgeMode?: number | string;
      elevation?: number | string;
      enableBackground?: number | string;
      end?: number | string;
      exponent?: number | string;
      externalResourcesRequired?: boolean;
      fill?: string;
      fillOpacity?: number | string;
      fillRule?: 'nonzero' | 'evenodd' | 'inherit';
      filter?: string;
      filterRes?: number | string;
      filterUnits?: number | string;
      floodColor?: number | string;
      floodOpacity?: number | string;
      focusable?: boolean | 'auto';
      fontFamily?: string;
      fontSize?: number | string;
      fontSizeAdjust?: number | string;
      fontStretch?: number | string;
      fontStyle?: number | string;
      fontVariant?: number | string;
      fontWeight?: number | string;
      format?: number | string;
      from?: number | string;
      fx?: number | string;
      fy?: number | string;
      g1?: number | string;
      g2?: number | string;
      glyphName?: number | string;
      glyphOrientationHorizontal?: number | string;
      glyphOrientationVertical?: number | string;
      glyphRef?: number | string;
      gradientTransform?: string;
      gradientUnits?: string;
      hanging?: number | string;
      horizAdvX?: number | string;
      horizOriginX?: number | string;
      href?: string;
      ideographic?: number | string;
      imageRendering?: number | string;
      in2?: number | string;
      in?: string;
      intercept?: number | string;
      k1?: number | string;
      k2?: number | string;
      k3?: number | string;
      k4?: number | string;
      k?: number | string;
      kernelMatrix?: number | string;
      kernelUnitLength?: number | string;
      kerning?: number | string;
      keyPoints?: number | string;
      keySplines?: number | string;
      keyTimes?: number | string;
      lengthAdjust?: number | string;
      letterSpacing?: number | string;
      lightingColor?: number | string;
      limitingConeAngle?: number | string;
      local?: number | string;
      markerEnd?: string;
      markerHeight?: number | string;
      markerMid?: string;
      markerStart?: string;
      markerUnits?: number | string;
      markerWidth?: number | string;
      mask?: string;
      maskContentUnits?: number | string;
      maskUnits?: number | string;
      mathematical?: number | string;
      mode?: number | string;
      numOctaves?: number | string;
      offset?: number | string;
      opacity?: number | string;
      operator?: number | string;
      order?: number | string;
      orient?: number | string;
      orientation?: number | string;
      origin?: number | string;
      overflow?: number | string;
      overlinePosition?: number | string;
      overlineThickness?: number | string;
      paintOrder?: number | string;
      panose1?: number | string;
      path?: string;
      pathLength?: number | string;
      patternContentUnits?: string;
      patternTransform?: number | string;
      patternUnits?: string;
      pointerEvents?: number | string;
      points?: string;
      pointsAtX?: number | string;
      pointsAtY?: number | string;
      pointsAtZ?: number | string;
      preserveAlpha?: boolean;
      preserveAspectRatio?: string;
      primitiveUnits?: number | string;
      r?: number | string;
      radius?: number | string;
      refX?: number | string;
      refY?: number | string;
      renderingIntent?: number | string;
      repeatCount?: number | string;
      repeatDur?: number | string;
      requiredExtensions?: number | string;
      requiredFeatures?: number | string;
      restart?: number | string;
      result?: string;
      rotate?: number | string;
      rx?: number | string;
      ry?: number | string;
      scale?: number | string;
      seed?: number | string;
      shapeRendering?: number | string;
      slope?: number | string;
      spacing?: number | string;
      specularConstant?: number | string;
      specularExponent?: number | string;
      speed?: number | string;
      spreadMethod?: string;
      startOffset?: number | string;
      stdDeviation?: number | string;
      stemh?: number | string;
      stemv?: number | string;
      stitchTiles?: number | string;
      stopColor?: string;
      stopOpacity?: number | string;
      strikethroughPosition?: number | string;
      strikethroughThickness?: number | string;
      string?: number | string;
      stroke?: string;
      strokeDasharray?: string | number;
      strokeDashoffset?: string | number;
      strokeLinecap?: 'butt' | 'round' | 'square' | 'inherit';
      strokeLinejoin?: 'miter' | 'round' | 'bevel' | 'inherit';
      strokeMiterlimit?: number | string;
      strokeOpacity?: number | string;
      strokeWidth?: number | string;
      surfaceScale?: number | string;
      systemLanguage?: number | string;
      tableValues?: number | string;
      targetX?: number | string;
      targetY?: number | string;
      textAnchor?: string;
      textDecoration?: number | string;
      textLength?: number | string;
      textRendering?: number | string;
      to?: number | string;
      transform?: string;
      u1?: number | string;
      u2?: number | string;
      underlinePosition?: number | string;
      underlineThickness?: number | string;
      unicode?: number | string;
      unicodeBidi?: number | string;
      unicodeRange?: number | string;
      unitsPerEm?: number | string;
      vAlphabetic?: number | string;
      values?: string;
      vectorEffect?: number | string;
      version?: string;
      vertAdvY?: number | string;
      vertOriginX?: number | string;
      vertOriginY?: number | string;
      vHanging?: number | string;
      vIdeographic?: number | string;
      viewBox?: string;
      viewTarget?: number | string;
      visibility?: number | string;
      vMathematical?: number | string;
      widths?: number | string;
      wordSpacing?: number | string;
      writingMode?: number | string;
      x1?: number | string;
      x2?: number | string;
      x?: number | string;
      xChannelSelector?: string;
      xHeight?: number | string;
      xlinkActuate?: string;
      xlinkArcrole?: string;
      xlinkHref?: string;
      xlinkRole?: string;
      xlinkShow?: string;
      xlinkTitle?: string;
      xlinkType?: string;
      xmlBase?: string;
      xmlLang?: string;
      xmlns?: string;
      xmlnsXlink?: string;
      xmlSpace?: string;
      y1?: number | string;
      y2?: number | string;
      y?: number | string;
      yChannelSelector?: string;
      z?: number | string;
      zoomAndPan?: string;
    }
    
    interface AriaAttributes {
      'aria-activedescendant'?: string;
      'aria-atomic'?: boolean | 'false' | 'true';
      'aria-autocomplete'?: 'none' | 'inline' | 'list' | 'both';
      'aria-busy'?: boolean | 'false' | 'true';
      'aria-checked'?: boolean | 'false' | 'mixed' | 'true';
      'aria-colcount'?: number;
      'aria-colindex'?: number;
      'aria-colspan'?: number;
      'aria-controls'?: string;
      'aria-current'?: boolean | 'false' | 'true' | 'page' | 'step' | 'location' | 'date' | 'time';
      'aria-describedby'?: string;
      'aria-details'?: string;
      'aria-disabled'?: boolean | 'false' | 'true';
      'aria-dropeffect'?: 'none' | 'copy' | 'execute' | 'link' | 'move' | 'popup';
      'aria-errormessage'?: string;
      'aria-expanded'?: boolean | 'false' | 'true';
      'aria-flowto'?: string;
      'aria-grabbed'?: boolean | 'false' | 'true';
      'aria-haspopup'?: boolean | 'false' | 'true' | 'menu' | 'listbox' | 'tree' | 'grid' | 'dialog';
      'aria-hidden'?: boolean | 'false' | 'true';
      'aria-invalid'?: boolean | 'false' | 'true' | 'grammar' | 'spelling';
      'aria-keyshortcuts'?: string;
      'aria-label'?: string;
      'aria-labelledby'?: string;
      'aria-level'?: number;
      'aria-live'?: 'off' | 'assertive' | 'polite';
      'aria-modal'?: boolean | 'false' | 'true';
      'aria-multiline'?: boolean | 'false' | 'true';
      'aria-multiselectable'?: boolean | 'false' | 'true';
      'aria-orientation'?: 'horizontal' | 'vertical';
      'aria-owns'?: string;
      'aria-placeholder'?: string;
      'aria-posinset'?: number;
      'aria-pressed'?: boolean | 'false' | 'mixed' | 'true';
      'aria-readonly'?: boolean | 'false' | 'true';
      'aria-relevant'?: 'additions' | 'additions removals' | 'additions text' | 'all' | 'removals' | 'removals additions' | 'removals text' | 'text' | 'text additions' | 'text removals';
      'aria-required'?: boolean | 'false' | 'true';
      'aria-roledescription'?: string;
      'aria-rowcount'?: number;
      'aria-rowindex'?: number;
      'aria-rowspan'?: number;
      'aria-selected'?: boolean | 'false' | 'true';
      'aria-setsize'?: number;
      'aria-sort'?: 'none' | 'ascending' | 'descending' | 'other';
      'aria-valuemax'?: number;
      'aria-valuemin'?: number;
      'aria-valuenow'?: number;
      'aria-valuetext'?: string;
    }
    
    interface DOMAttributes<T> {
      children?: ReactNode;
      dangerouslySetInnerHTML?: { __html: string };
      onClick?: (event: any) => void;
      onChange?: (event: any) => void;
      onSubmit?: (event: any) => void;
      onFocus?: (event: any) => void;
      onBlur?: (event: any) => void;
      onKeyDown?: (event: any) => void;
      onKeyUp?: (event: any) => void;
      onKeyPress?: (event: any) => void;
      onMouseDown?: (event: any) => void;
      onMouseUp?: (event: any) => void;
      onMouseEnter?: (event: any) => void;
      onMouseLeave?: (event: any) => void;
      onMouseMove?: (event: any) => void;
      onMouseOver?: (event: any) => void;
      onMouseOut?: (event: any) => void;
      onScroll?: (event: any) => void;
      onWheel?: (event: any) => void;
      onDrag?: (event: any) => void;
      onDragEnd?: (event: any) => void;
      onDragEnter?: (event: any) => void;
      onDragLeave?: (event: any) => void;
      onDragOver?: (event: any) => void;
      onDragStart?: (event: any) => void;
      onDrop?: (event: any) => void;
      onTouchCancel?: (event: any) => void;
      onTouchEnd?: (event: any) => void;
      onTouchMove?: (event: any) => void;
      onTouchStart?: (event: any) => void;
      onInput?: (event: any) => void;
      onInvalid?: (event: any) => void;
      onLoad?: (event: any) => void;
      onError?: (event: any) => void;
      onAnimationStart?: (event: any) => void;
      onAnimationEnd?: (event: any) => void;
      onAnimationIteration?: (event: any) => void;
      onTransitionEnd?: (event: any) => void;
    }
    
    interface ClassAttributes<T> {
      key?: Key;
      ref?: Ref<T>;
    }
    
    interface CSSProperties {
      [key: string]: any;
    }
    
    interface HTMLAttributes<T> extends AriaAttributes, DOMAttributes<T> {
      accessKey?: string;
      className?: string;
      contentEditable?: boolean | 'true' | 'false' | 'inherit';
      contextMenu?: string;
      dir?: string;
      draggable?: boolean | 'true' | 'false';
      hidden?: boolean;
      id?: string;
      lang?: string;
      placeholder?: string;
      slot?: string;
      spellCheck?: boolean | 'true' | 'false';
      style?: CSSProperties;
      tabIndex?: number;
      title?: string;
      translate?: 'yes' | 'no';
      radioGroup?: string;
      role?: string;
      about?: string;
      datatype?: string;
      inlist?: any;
      prefix?: string;
      property?: string;
      resource?: string;
      typeof?: string;
      vocab?: string;
      autoCapitalize?: string;
      autoCorrect?: string;
      autoSave?: string;
      color?: string;
      itemProp?: string;
      itemScope?: boolean;
      itemType?: string;
      itemID?: string;
      itemRef?: string;
      results?: number;
      security?: string;
      unselectable?: 'on' | 'off';
      inputMode?: 'none' | 'text' | 'tel' | 'url' | 'email' | 'numeric' | 'decimal' | 'search';
      is?: string;
    }
    
    // Hooks
    function useState<T>(initialState: T | (() => T)): [T, (value: T | ((prevState: T) => T)) => void];
    function useEffect(effect: () => void | (() => void), deps?: any[]): void;
    function useContext<T>(context: Context<T>): T;
    function useReducer<R extends (state: any, action: any) => any>(
      reducer: R,
      initialState: Parameters<R>[0]
    ): [Parameters<R>[0], (action: Parameters<R>[1]) => void];
    function useCallback<T extends (...args: any[]) => any>(callback: T, deps: any[]): T;
    function useMemo<T>(factory: () => T, deps: any[]): T;
    function useRef<T>(initialValue: T): { current: T };
    function useRef<T = undefined>(): { current: T | undefined };
    function useLayoutEffect(effect: () => void | (() => void), deps?: any[]): void;
    function useImperativeHandle<T, R extends T>(ref: Ref<T> | undefined, init: () => R, deps?: any[]): void;
    function useDebugValue<T>(value: T, format?: (value: T) => any): void;
    
    interface Context<T> {
      Provider: Provider<T>;
      Consumer: Consumer<T>;
      displayName?: string;
    }
    
    interface Provider<T> {
      (props: { value: T; children?: ReactNode }): ReactElement | null;
    }
    
    interface Consumer<T> {
      (props: { children: (value: T) => ReactNode }): ReactElement | null;
    }
    
    function createContext<T>(defaultValue: T): Context<T>;
    function createElement(type: any, props?: any, ...children: ReactNode[]): ReactElement;
    function cloneElement(element: ReactElement, props?: any, ...children: ReactNode[]): ReactElement;
    function isValidElement(object: {} | null | undefined): object is ReactElement;
    function memo<P extends object>(
      Component: FunctionComponent<P>,
      propsAreEqual?: (prevProps: Readonly<P>, nextProps: Readonly<P>) => boolean
    ): FunctionComponent<P>;
    function forwardRef<T, P = {}>(
      render: (props: P, ref: Ref<T>) => ReactElement | null
    ): (props: P & { ref?: Ref<T> }) => ReactElement | null;
    function lazy<T extends FunctionComponent<any>>(
      factory: () => Promise<{ default: T }>
    ): T;
    
    const Fragment: FunctionComponent<{ children?: ReactNode }>;
    const StrictMode: FunctionComponent<{ children?: ReactNode }>;
    const Suspense: FunctionComponent<{ children?: ReactNode; fallback?: ReactNode }>;
  }
}

declare module 'react-dom' {
  export function render(element: React.ReactElement, container: Element | null): void;
  export function hydrate(element: React.ReactElement, container: Element | null): void;
  export function unmountComponentAtNode(container: Element): boolean;
  export function createPortal(children: React.ReactNode, container: Element): React.ReactElement;
  export function flushSync<R>(fn: () => R): R;
}
